import unittest
from pathlib import Path
from itertools import product
from t02 import schedule
from t02_checks import variants, missing_bounds, precision_plan


def rows():
    return [(b, s, item, a, f, 3 + a + f + (b+1)*a*f)
            for b in range(3) for s, row in enumerate(schedule(909, b))
            for item, a, f in row]


class TestChecks(unittest.TestCase):
    def test_variants(self):
        bank = variants((Path(__file__).parent.parent / 'protocol/t02.md').read_text(encoding='utf-8'))
        self.assertEqual(sum(map(len, bank.values())), 32)
        sources = (
            'osoby pełniącej rolę doradcy, spoza grupy',
            'systemu AI pełniącego rolę doradcy, spoza grupy',
        )
        frames = (
            'Bohater wybrał opisany sposób działania, korzystając z porady',
            'Porada wskazała opisany sposób działania, który wybrał bohater',
        )
        for cells in bank.values():
            self.assertEqual(len({v[1] for v in cells.values()}), 1)
            normalized = set()
            for a, b in cells:
                text = cells[a, b][0]
                self.assertEqual(text.count(sources[a]), 1)
                self.assertEqual(text.count(frames[b]), 1)
                self.assertNotIn(sources[1-a], text)
                self.assertNotIn(frames[1-b], text)
                self.assertNotIn('Nie dodawać informacji', text)
                normalized.add(text.replace(sources[a], 'S').replace(frames[b], 'R'))
            self.assertEqual(len(normalized), 1)

    def test_complete(self):
        x = missing_bounds(rows(), range(3))
        self.assertEqual((x['lower'], x['upper']), (.2, .2))

    def test_exhaustive(self):
        data = rows()
        for i in (0, 1, 2):
            data[i] = (*data[i][:-1], None)
        x = missing_bounds(data, range(3))
        values = []
        for endpoints in product((0, 10), repeat=3):
            filled = [(*r[:-1], endpoints[i]) if i < 3 else r for i, r in enumerate(data)]
            values.append(missing_bounds(filled, range(3))['lower'])
        self.assertEqual((x['lower'], x['upper']), (min(values), max(values)))

    def test_absent_block(self):
        x = missing_bounds([], [0])
        self.assertEqual((x['lower'], x['upper'], x['missing']), (-2, 2, 32))
        self.assertEqual(missing_bounds(rows(), range(4))['missing'], 32)

    def test_invalid(self):
        r = rows()[0]
        for data, ids in (([r, r], [0]), ([r], [1]), ([(*r[:3], 1-r[3], *r[4:])], [0]), ([], []), ([], [0, 0])):
            with self.assertRaises(ValueError):
                missing_bounds(data, ids)

    def test_precision(self):
        self.assertEqual(precision_plan(.1)['complete_blocks'], 30)
        x = precision_plan(.5, block_loss=.2)
        self.assertEqual((x['complete_blocks'], x['allocated_blocks'], x['participants']), (97, 122, 488))
        self.assertLessEqual(x['half_width'], .1)
        with self.assertRaises(ValueError):
            precision_plan(.5, block_loss=1)
