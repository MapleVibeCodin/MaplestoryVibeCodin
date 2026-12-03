"""Structural and transition regression for one-shot placement."""
import ast
import pathlib
import unittest
from performance_recorder import Transition
class AutoShopTests(unittest.TestCase):
    def test_requires_observed_transition(self):
        d=Transition()
        for i,v in enumerate([False,False,True,True,False,False]):
            events=d.observe(i*.05,v)
        self.assertEqual(events[0][0],'black_end')
    def test_no_startup_dark_transition(self):
        d=Transition()
        for i,v in enumerate([True,True,False,False]):
            events=d.observe(i*.05,v)
        self.assertEqual(events,[])
    def test_gap_cancels_transition(self):
        d=Transition()
        for t,v in [(0,False),(.05,False),(.1,True),(.15,True),(.6,False),(.65,False)]:
            events=d.observe(t,v)
        self.assertEqual(events,[])
    def test_one_shot_and_no_click_or_focus(self):
        tree=ast.parse(pathlib.Path(__file__).with_name('fm_rush.py').read_text(encoding='utf-8'))
        cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='FMApp')
        method=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='_auto_shop_tick')
        code=ast.unparse(method)
        self.assertEqual(code.count('move_cursor_on_screen('),1)
        self.assertIn('cancel()\n        problem = move_cursor_on_screen',code)
        self.assertIn('_shop_preview_estimated',code)
        self.assertNotIn('focus_force',code)
        self.assertNotIn('mouse_event',code)
if __name__=='__main__':unittest.main()
