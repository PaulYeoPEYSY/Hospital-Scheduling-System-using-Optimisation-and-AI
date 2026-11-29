"""R18 black-box acceptance cases — each Excel TC is its own pytest function.

These are test designs prepared before application implementation.
The adapter is responsible for applying the input and reading observable results.
"""

from common import assert_observation


def test_tc30_r18(app_runner):
    """TC30 [Functional]: Open workload graph for a nurse with three configured 7-hour morning shifts in a selected week."""
    case = {'test_id': 'TC30',
     'req_id': 'R18',
     'test_type': 'Functional',
     'scenario': 'Open workload graph for a nurse with three configured 7-hour morning shifts '
                 'in a selected week.',
     'expected_outcome': 'Graph represents 21 rostered hours for the correct nurse and period.',
     'given': {'staff_id': 'S001', 'shift_hours': [7, 7, 7], 'period': '2026-12-07/2026-12-13'},
     'expected_observation': {'graphed_hours': 21}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc31_r18(app_runner):
    """TC31 [Validation]: Display utilisation for 21 scheduled hours against a configured 42-hour weekly capacity."""
    case = {'test_id': 'TC31',
     'req_id': 'R18',
     'test_type': 'Validation',
     'scenario': 'Display utilisation for 21 scheduled hours against a configured 42-hour '
                 'weekly capacity.',
     'expected_outcome': 'Graph shows 50% utilisation if percentage utilisation is '
                         'implemented; source hours remain 21.',
     'given': {'staff_id': 'S001', 'scheduled_hours': 21, 'capacity_hours': 42},
     'expected_observation': {'graphed_hours': 21, 'utilisation_pct': 50.0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc32_r18(app_runner):
    """TC32 [Edge]: Open workload graph for a staff member with no shifts in the selected period."""
    case = {'test_id': 'TC32',
     'req_id': 'R18',
     'test_type': 'Edge',
     'scenario': 'Open workload graph for a staff member with no shifts in the selected '
                 'period.',
     'expected_outcome': 'Graph indicates 0 scheduled hours or a clear no-data display without '
                         'errors.',
     'given': {'staff_id': 'S001', 'shift_hours': []},
     'expected_observation': {'graphed_hours': 0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc33_r18(app_runner):
    """TC33 [Validation]: Display a 42-hour weekly workload against a configured nurse capacity of 42 hours."""
    case = {'test_id': 'TC33',
     'req_id': 'R18',
     'test_type': 'Validation',
     'scenario': 'Display a 42-hour weekly workload against a configured nurse capacity of 42 '
                 'hours.',
     'expected_outcome': 'Graph reflects the full capacity (100% if a percentage scale is '
                         'used).',
     'given': {'staff_id': 'S001', 'scheduled_hours': 42, 'capacity_hours': 42},
     'expected_observation': {'graphed_hours': 42, 'utilisation_pct': 100.0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc34_r18(app_runner):
    """TC34 [Negative]: Inspect a previously imported/recorded workload of 49 hours with a configured 42-hour capacity."""
    case = {'test_id': 'TC34',
     'req_id': 'R18',
     'test_type': 'Negative',
     'scenario': 'Inspect a previously imported/recorded workload of 49 hours with a '
                 'configured 42-hour capacity.',
     'expected_outcome': 'Graph faithfully represents the out-of-limit workload rather than '
                         'truncating it at 42; rule breach is not concealed.',
     'given': {'staff_id': 'S001', 'imported_scheduled_hours': 49, 'capacity_hours': 42},
     'expected_observation': {'graphed_hours': 49}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc35_r18(app_runner):
    """TC35 [Functional]: Change workload graph filter from one staff member to another with different rostered hours."""
    case = {'test_id': 'TC35',
     'req_id': 'R18',
     'test_type': 'Functional',
     'scenario': 'Change workload graph filter from one staff member to another with different '
                 'rostered hours.',
     'expected_outcome': 'Chart changes to the selected staff member’s data.',
     'given': {'staff_hours': {'S001': 7, 'S002': 21}, 'filter_staff_ids': ['S001', 'S002']},
     'expected_observation': {'staff_filter_changes_data': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc36_r18(app_runner):
    """TC36 [Functional]: Change workload graph period from one week to another with different assigned shifts."""
    case = {'test_id': 'TC36',
     'req_id': 'R18',
     'test_type': 'Functional',
     'scenario': 'Change workload graph period from one week to another with different '
                 'assigned shifts.',
     'expected_outcome': 'Chart shows the selected period only and uses the correct totals.',
     'given': {'week_hours': {'2026-12-07': 7, '2026-12-14': 21}},
     'expected_observation': {'period_filter_changes_data': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc37_r18(app_runner):
    """TC37 [Validation]: Remove one 7-hour shift from a 28-hour draft roster and refresh the workload graph."""
    case = {'test_id': 'TC37',
     'req_id': 'R18',
     'test_type': 'Validation',
     'scenario': 'Remove one 7-hour shift from a 28-hour draft roster and refresh the workload '
                 'graph.',
     'expected_outcome': 'Graph updates from 28 to 21 scheduled hours to match the changed '
                         'roster.',
     'given': {'staff_id': 'S001', 'original_hours': 28, 'removed_shift_hours': 7},
     'expected_observation': {'hours_before': 28, 'hours_after': 21}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc62_r18(app_runner):
    """TC62 [Edge]: Select a 7-day graph period that straddles two months."""
    case = {'test_id': 'TC62',
     'req_id': 'R18',
     'test_type': 'Edge',
     'scenario': 'Select a 7-day graph period that straddles two months.',
     'expected_outcome': 'The workload graph counts only the selected seven-day window, '
                         'including its start and end days.',
     'given': {'period_start': '2026-11-28', 'period_end': '2026-12-04'},
     'expected_observation': {'period_days': 7, 'cross_month_values_correct': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc63_r18(app_runner):
    """TC63 [Negative]: Apply an invalid reporting date range to the graph, if custom start and end dates are supported."""
    case = {'test_id': 'TC63',
     'req_id': 'R18',
     'test_type': 'Negative',
     'scenario': 'Apply an invalid reporting date range to the graph, if custom start and end '
                 'dates are supported.',
     'expected_outcome': 'The invalid range is rejected or a clear validation message appears; '
                         'no misleading graph is displayed.',
     'given': {'period_start': '2026-12-13', 'period_end': '2026-12-07'},
     'expected_observation': {'accepted': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc64_r18(app_runner):
    """TC64 [Edge]: View graph data where scheduled hours are exactly 0 with a configured positive capacity."""
    case = {'test_id': 'TC64',
     'req_id': 'R18',
     'test_type': 'Edge',
     'scenario': 'View graph data where scheduled hours are exactly 0 with a configured '
                 'positive capacity.',
     'expected_outcome': 'Graph shows zero workload and 0% utilisation without dividing by '
                         'zero or dropping the staff member.',
     'given': {'scheduled_hours': 0, 'capacity_hours': 42},
     'expected_observation': {'graphed_hours': 0, 'utilisation_pct': 0.0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc65_r18(app_runner):
    """TC65 [Negative]: Request a staff workload graph for a nonexistent or inaccessible staff record."""
    case = {'test_id': 'TC65',
     'req_id': 'R18',
     'test_type': 'Negative',
     'scenario': 'Request a staff workload graph for a nonexistent or inaccessible staff '
                 'record.',
     'expected_outcome': "The system shows a suitable error/empty state, not another person's "
                         'chart.',
     'given': {'staff_id': 'UNKNOWN'},
     'expected_observation': {'found': False}}
    observed = app_runner(case)
    assert_observation(case, observed)
