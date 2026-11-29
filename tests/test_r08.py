"""R08 black-box acceptance cases — each Excel TC is its own pytest function.

These are test designs prepared before application implementation.
The adapter is responsible for applying the input and reading observable results.
"""

from common import assert_observation


def test_tc08_r08(app_runner):
    """TC08 [Functional]: Generate a scheduling report for a selected published 7-day roster."""
    case = {'test_id': 'TC08',
     'req_id': 'R08',
     'test_type': 'Functional',
     'scenario': 'Generate a scheduling report for a selected published 7-day roster.',
     'expected_outcome': 'A weekly report for that roster period is produced and reflects the '
                         'selected roster.',
     'given': {'roster_status': 'published', 'start': '2026-12-07', 'end': '2026-12-13'},
     'expected_observation': {'report_generated': True, 'period_days': 7}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc09_r08(app_runner):
    """TC09 [Functional]: Generate a scheduling report for a selected published four-week roster."""
    case = {'test_id': 'TC09',
     'req_id': 'R08',
     'test_type': 'Functional',
     'scenario': 'Generate a scheduling report for a selected published four-week roster.',
     'expected_outcome': 'A monthly/four-week scheduling report is produced for the selected '
                         'roster horizon.',
     'given': {'roster_status': 'published', 'start': '2026-12-07', 'end': '2027-01-03'},
     'expected_observation': {'report_generated': True, 'period_days': 28}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc10_r08(app_runner):
    """TC10 [Validation]: Use two published roster periods with different staff assignments and generate the report for only one."""
    case = {'test_id': 'TC10',
     'req_id': 'R08',
     'test_type': 'Validation',
     'scenario': 'Use two published roster periods with different staff assignments and '
                 'generate the report for only one.',
     'expected_outcome': 'Report includes assignments for the selected period, not records '
                         'from the other period.',
     'given': {'selected_period': '2026-12-07/2026-12-13',
               'other_period': '2026-12-14/2026-12-20'},
     'expected_observation': {'selected_period_only': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc11_r08(app_runner):
    """TC11 [Edge]: Generate a report for a selected period with no roster assignments."""
    case = {'test_id': 'TC11',
     'req_id': 'R08',
     'test_type': 'Edge',
     'scenario': 'Generate a report for a selected period with no roster assignments.',
     'expected_outcome': 'Report displays no scheduling records or a clear empty-state '
                         'message, rather than fabricated shifts.',
     'given': {'roster_assignments': [], 'start': '2026-12-07', 'end': '2026-12-13'},
     'expected_observation': {'assignment_count': 0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc12_r08(app_runner):
    """TC12 [Validation]: Generate a report for a 7-day period where shifts exist on the first and last day."""
    case = {'test_id': 'TC12',
     'req_id': 'R08',
     'test_type': 'Validation',
     'scenario': 'Generate a report for a 7-day period where shifts exist on the first and '
                 'last day.',
     'expected_outcome': 'Both boundary-day shifts are included; no out-of-period shifts '
                         'appear.',
     'given': {'start': '2026-12-07',
               'end': '2026-12-13',
               'shift_dates': ['2026-12-07', '2026-12-13']},
     'expected_observation': {'includes_both_boundary_days': True, 'outside_period_count': 0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc13_r08(app_runner):
    """TC13 [Validation]: Compare the generated report with a known 7-day roster covering two wards and multiple staff."""
    case = {'test_id': 'TC13',
     'req_id': 'R08',
     'test_type': 'Validation',
     'scenario': 'Compare the generated report with a known 7-day roster covering two wards '
                 'and multiple staff.',
     'expected_outcome': 'Reported staff, ward and shift assignments match the roster for that '
                         'period.',
     'given': {'staff_ids': ['S001', 'S002'],
               'wards': ['ED', 'ICU'],
               'report_period': '2026-12-07/2026-12-13'},
     'expected_observation': {'matches_seed_roster': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc14_r08(app_runner):
    """TC14 [Negative]: Request a report with an invalid date range (end before start), where the report interface accepts date ranges."""
    case = {'test_id': 'TC14',
     'req_id': 'R08',
     'test_type': 'Negative',
     'scenario': 'Request a report with an invalid date range (end before start), where the '
                 'report interface accepts date ranges.',
     'expected_outcome': 'System rejects the invalid period with a clear validation message; '
                         'it does not present a misleading report.',
     'given': {'start': '2026-12-13', 'end': '2026-12-07'},
     'expected_observation': {'accepted': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc50_r08(app_runner):
    """TC50 [Edge]: Generate a weekly report for a roster period spanning December and January."""
    case = {'test_id': 'TC50',
     'req_id': 'R08',
     'test_type': 'Edge',
     'scenario': 'Generate a weekly report for a roster period spanning December and January.',
     'expected_outcome': 'The report includes the correct seven-day period across the year '
                         'boundary without losing assignments.',
     'given': {'start': '2026-12-28', 'end': '2027-01-03'},
     'expected_observation': {'report_generated': True, 'includes_year_boundary': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc51_r08(app_runner):
    """TC51 [Negative]: Request a report for a roster period that does not exist."""
    case = {'test_id': 'TC51',
     'req_id': 'R08',
     'test_type': 'Negative',
     'scenario': 'Request a report for a roster period that does not exist.',
     'expected_outcome': 'The system reports that no matching roster/report is available and '
                         'does not invent data.',
     'given': {'period': '2027-06-01/2027-06-07', 'roster_exists': False},
     'expected_observation': {'report_found': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc52_r08(app_runner):
    """TC52 [Edge]: Generate a four-week scheduling report that includes February 29 in a leap year."""
    case = {'test_id': 'TC52',
     'req_id': 'R08',
     'test_type': 'Edge',
     'scenario': 'Generate a four-week scheduling report that includes February 29 in a leap '
                 'year.',
     'expected_outcome': 'The report includes shifts on February 29 and covers the full '
                         'selected four-week roster period.',
     'given': {'start': '2028-02-12', 'end': '2028-03-10'},
     'expected_observation': {'includes_feb_29': True, 'period_days': 28}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc53_r08(app_runner):
    """TC53 [Negative]: Attempt to generate a scheduling report without selecting a required roster or reporting period."""
    case = {'test_id': 'TC53',
     'req_id': 'R08',
     'test_type': 'Negative',
     'scenario': 'Attempt to generate a scheduling report without selecting a required roster '
                 'or reporting period.',
     'expected_outcome': 'The application requests a valid selection or displays an '
                         'appropriate error instead of producing an unrelated report.',
     'given': {'selected_period': None},
     'expected_observation': {'accepted': False}}
    observed = app_runner(case)
    assert_observation(case, observed)
