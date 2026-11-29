from dataclasses import replace
from print_folio.settings import SPEC
from print_folio.press_hold.allocation import choose
from print_folio.press_hold.business import evaluate
from print_folio.press_hold.service import Candidate


def candidate(ticket, group, score, units=1, route='普通', held=None, raw=(0,0,0,0), zone=None):
    return Candidate(ticket, group, zone or SPEC['zones'][0], .5, raw, score, units, route, held, None)


def test_field_rule_with_known_readings(bench):
    record = bench.split.pending[0]
    assert evaluate(record,(.7,.6,.5,.78),.9,.4,0)[3] == '高速套版前旧样'


def test_domain_allocation_with_exact_expected_tasks():
    rows = [candidate('a','g',4,route='套准'),candidate('b','g',3,route='套准'),candidate('c','h',2,route='墨密度')]
    assert choose(rows, 2) == {'a':1,'c':1}
    assert choose(list(reversed(rows)), 2) == {'a':1,'c':1}
