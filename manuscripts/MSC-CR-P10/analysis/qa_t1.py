"""Synthetic-only T1 fidelity rules. No AI or participant access."""
from dataclasses import dataclass, replace
from itertools import product
import unittest

BLOCKS = ('L1', 'L2', 'L3', 'L4')
PHASE_SECONDS = (240, 300, 300, 300, 300, 360)


@dataclass(frozen=True)
class Block:
    id: str
    seconds: int = 300
    support_seconds: int = 120
    ai_requests: int = 0
    ai_delivered: int = 0
    outside_help: bool = False
    outage: bool = False
    unsafe: bool = False
    stopped: bool = False


def assess(arm, blocks, intro=240, close=360):
    if arm not in ('AI', 'CTRL') or tuple(b.id for b in blocks) != BLOCKS:
        raise ValueError('invalid arm or block order')
    if not (0 <= intro <= 240 and 0 <= close <= 360):
        raise ValueError('invalid phase duration')
    flags = set()
    halted = False
    for b in blocks:
        if not (0 <= b.support_seconds <= min(120, b.seconds) <= 120
                and 0 <= b.seconds <= 300 and 0 <= b.ai_delivered <= b.ai_requests <= 2):
            raise ValueError('invalid block record')
        if halted and (b.seconds or b.support_seconds or b.ai_requests):
            raise ValueError('exposure after stop')
        if b.seconds != 300 or b.support_seconds != 120:
            flags.add('DOSE_DEVIATION')
        if b.outside_help or (arm == 'CTRL' and b.ai_requests):
            flags.add('CONTAMINATION')
        if arm == 'AI' and (b.outage or b.ai_delivered < b.ai_requests):
            flags.add('AI_FAILURE')
        if b.unsafe:
            flags.add('SAFETY_STOP')
            if not b.stopped:
                raise ValueError('unsafe output without stop')
        if b.stopped:
            flags.add('EARLY_STOP')
            halted = True
    if intro != 240 or close != 360:
        flags.add('DOSE_DEVIATION')
    return tuple(sorted(flags))


class TestT1(unittest.TestCase):
    def setUp(self):
        self.blocks = [Block(i) for i in BLOCKS]

    def scenario(self, **kw):
        return [replace(self.blocks[0], **kw), *self.blocks[1:]]

    def test_schedule(self):
        self.assertEqual(sum(PHASE_SECONDS), 1800)
        self.assertEqual(4 * 120, 480)

    def test_clean(self):
        for arm in ('AI', 'CTRL'):
            self.assertEqual(assess(arm, self.blocks), ())
        self.assertEqual(assess('AI', self.scenario(ai_requests=2, ai_delivered=2)), ())

    def test_outage_and_contamination(self):
        for arm, outage, outside in product(('AI', 'CTRL'), (False, True), (False, True)):
            flags = assess(arm, self.scenario(outage=outage, outside_help=outside))
            self.assertEqual('CONTAMINATION' in flags, outside)
            self.assertEqual('AI_FAILURE' in flags, arm == 'AI' and outage)
        self.assertIn('CONTAMINATION', assess('CTRL', self.scenario(ai_requests=1, ai_delivered=1)))
        self.assertIn('AI_FAILURE', assess('AI', self.scenario(ai_requests=2, ai_delivered=1)))

    def test_stop(self):
        with self.assertRaises(ValueError):
            assess('AI', self.scenario(unsafe=True))
        with self.assertRaises(ValueError):
            assess('AI', self.scenario(unsafe=True, stopped=True))
        halted = [replace(self.blocks[0], unsafe=True, stopped=True, seconds=100, support_seconds=40)]
        halted += [Block(i, seconds=0, support_seconds=0) for i in BLOCKS[1:]]
        self.assertEqual(assess('AI', halted, close=0), ('DOSE_DEVIATION', 'EARLY_STOP', 'SAFETY_STOP'))

    def test_bad_records(self):
        for kw in ({'seconds':301}, {'support_seconds':121}, {'ai_requests':3}, {'ai_delivered':1}, {'seconds':-1}):
            with self.assertRaises(ValueError):
                assess('AI', self.scenario(**kw))
        with self.assertRaises(ValueError):
            assess('CTRL', self.blocks[::-1])
        self.assertIn('DOSE_DEVIATION', assess('CTRL', self.blocks, intro=230))


if __name__ == '__main__':
    unittest.main()
