"""R04 black-box acceptance cases — each Excel TC is its own pytest function.

These are test designs prepared before application implementation.
The adapter is responsible for applying the input and reading observable results.
"""

from common import assert_observation


def test_tc01_r04(app_runner):
    """TC01 [Functional]: View staff KPI totals for a nurse scheduled for six 7-hour morning shifts in the selected week."""
    case = {'test_id': 'TC01',
     'req_id': 'R04',
     'test_type': 'Functional',
     'scenario': 'View staff KPI totals for a nurse scheduled for six 7-hour morning shifts in '
                 'the selected week.',
     'expected_outcome': 'Dashboard shows 42 rostered hours for the selected staff and week; '
                         'values match the roster.',
     'given': {'staff_id': 'S001',
               'role': 'nurse',
               'shift_hours': [7, 7, 7, 7, 7, 7],
               'weekly_limit': 42,
               'week_start': '2026-12-07'},
     'expected_observation': {'scheduled_hours': 42}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc02_r04(app_runner):
    """TC02 [Validation]: Compare KPI hours for a staff member with a known roster containing two 7-hour morning shifts and one 11-hour night shif"""
    case = {'test_id': 'TC02',
     'req_id': 'R04',
     'test_type': 'Validation',
     'scenario': 'Compare KPI hours for a staff member with a known roster containing two '
                 '7-hour morning shifts and one 11-hour night shift.',
     'expected_outcome': 'Displayed rostered hours total 25 and match the underlying shift '
                         'assignments and configured shift durations.',
     'given': {'staff_id': 'S001', 'shift_hours': [7, 7, 11], 'week_start': '2026-12-07'},
     'expected_observation': {'scheduled_hours': 25}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc03_r04(app_runner):
    """TC03 [Edge]: View KPIs for a staff member with no rostered shifts in the selected period."""
    case = {'test_id': 'TC03',
     'req_id': 'R04',
     'test_type': 'Edge',
     'scenario': 'View KPIs for a staff member with no rostered shifts in the selected period.',
     'expected_outcome': 'Hours and on-call count display as zero; dashboard remains usable.',
     'given': {'staff_id': 'S001', 'shift_hours': [], 'on_call_dates': []},
     'expected_observation': {'scheduled_hours': 0, 'on_call_count': 0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc04_r04(app_runner):
    """TC04 [Validation]: Display a nurse rostered exactly 42 hours in one week with the configured nurse weekly limit set to 42 hours."""
    case = {'test_id': 'TC04',
     'req_id': 'R04',
     'test_type': 'Validation',
     'scenario': 'Display a nurse rostered exactly 42 hours in one week with the configured '
                 'nurse weekly limit set to 42 hours.',
     'expected_outcome': 'KPI shows 42 of 42 rostered hours; no over-limit value is falsely '
                         'reported.',
     'given': {'staff_id': 'S001', 'shift_hours': [7, 7, 7, 7, 7, 7], 'weekly_limit': 42},
     'expected_observation': {'scheduled_hours': 42, 'weekly_limit': 42, 'over_limit': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc05_r04(app_runner):
    """TC05 [Negative]: Attempt to add a shift that would exceed the configured weekly limit for a nurse (42 hours in this test configuration)."""
    case = {'test_id': 'TC05',
     'req_id': 'R04',
     'test_type': 'Negative',
     'scenario': 'Attempt to add a shift that would exceed the configured weekly limit for a '
                 'nurse (42 hours in this test configuration).',
     'expected_outcome': 'The system prevents an invalid roster from being published or flags '
                         'it for correction; the displayed KPI never silently treats it as '
                         'compliant.',
     'given': {'staff_id': 'S001',
               'existing_hours': 42,
               'attempted_shift_hours': 7,
               'weekly_limit': 42},
     'expected_observation': {'accepted': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc06_r04(app_runner):
    """TC06 [Functional]: View staff member with two on-call duties recorded in the selected roster period."""
    case = {'test_id': 'TC06',
     'req_id': 'R04',
     'test_type': 'Functional',
     'scenario': 'View staff member with two on-call duties recorded in the selected roster '
                 'period.',
     'expected_outcome': 'KPI displays two on-call duties, consistent with the roster record.',
     'given': {'staff_id': 'S001', 'on_call_dates': ['2026-12-07', '2026-12-10']},
     'expected_observation': {'on_call_count': 2}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc07_r04(app_runner):
    """TC07 [Validation]: Change a draft staff assignment from an 11-hour night shift to a 7-hour morning shift, then reopen KPIs for the same per"""
    case = {'test_id': 'TC07',
     'req_id': 'R04',
     'test_type': 'Validation',
     'scenario': 'Change a draft staff assignment from an 11-hour night shift to a 7-hour '
                 'morning shift, then reopen KPIs for the same period.',
     'expected_outcome': 'Scheduled-hours KPI changes by 4 hours to match the updated roster; '
                         'on-call totals remain consistent.',
     'given': {'staff_id': 'S001',
               'original_shift_hours': 11,
               'replacement_shift_hours': 7,
               'draft': True},
     'expected_observation': {'hours_change': -4}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc46_r04(app_runner):
    """TC46 [Edge]: View a 42-hour nurse roster split across the last day of one week and the first day of the next."""
    case = {'test_id': 'TC46',
     'req_id': 'R04',
     'test_type': 'Edge',
     'scenario': 'View a 42-hour nurse roster split across the last day of one week and the '
                 'first day of the next.',
     'expected_outcome': "Each week's KPI includes only its own shifts; hours are not "
                         'double-counted at the period boundary.',
     'given': {'staff_id': 'S001',
               'shift_dates': ['2026-12-13', '2026-12-14'],
               'total_hours': 42},
     'expected_observation': {'no_double_count_across_weeks': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc47_r04(app_runner):
    """TC47 [Negative]: Request staff KPIs using a staff ID that does not exist."""
    case = {'test_id': 'TC47',
     'req_id': 'R04',
     'test_type': 'Negative',
     'scenario': 'Request staff KPIs using a staff ID that does not exist.',
     'expected_outcome': 'A clear staff-not-found or no-record message is shown; no other '
                         "staff member's KPIs are substituted.",
     'given': {'staff_id': 'NOT_A_REAL_STAFF'},
     'expected_observation': {'found': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc48_r04(app_runner):
    """TC48 [Edge]: View an 11-hour night shift crossing midnight at the end of the selected week."""
    case = {'test_id': 'TC48',
     'req_id': 'R04',
     'test_type': 'Edge',
     'scenario': 'View an 11-hour night shift crossing midnight at the end of the selected '
                 'week.',
     'expected_outcome': "The same shift is counted once according to the roster's configured "
                         'period convention; hours are not duplicated.',
     'given': {'staff_id': 'S001',
               'night_shift_start': '2026-12-13T21:00',
               'night_shift_end': '2026-12-14T08:00'},
     'expected_observation': {'night_shift_counted_once': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc49_r04(app_runner):
    """TC49 [Negative]: Try to enter a negative on-call duty count or negative working hours through an available staff/roster input."""
    case = {'test_id': 'TC49',
     'req_id': 'R04',
     'test_type': 'Negative',
     'scenario': 'Try to enter a negative on-call duty count or negative working hours through '
                 'an available staff/roster input.',
     'expected_outcome': 'Invalid negative values are rejected; displayed KPIs do not become '
                         'negative.',
     'given': {'invalid_input': {'on_call_count': -1, 'worked_hours': -7}},
     'expected_observation': {'accepted': False}}
    observed = app_runner(case)
    assert_observation(case, observed)
