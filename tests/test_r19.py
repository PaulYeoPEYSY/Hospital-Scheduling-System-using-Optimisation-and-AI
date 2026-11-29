"""R19 black-box acceptance cases — each Excel TC is its own pytest function.

These are test designs prepared before application implementation.
The adapter is responsible for applying the input and reading observable results.
"""

from common import assert_observation


def test_tc38_r19(app_runner):
    """TC38 [Functional]: Open ward resource visualisation for a shift with six scheduled nurses and two scheduled doctors."""
    case = {'test_id': 'TC38',
     'req_id': 'R19',
     'test_type': 'Functional',
     'scenario': 'Open ward resource visualisation for a shift with six scheduled nurses and '
                 'two scheduled doctors.',
     'expected_outcome': 'Ward view shows six nurses and two doctors for the selected ward and '
                         'shift.',
     'given': {'ward': 'ED', 'shift': '2026-12-11/Pagi', 'nurses': 6, 'doctors': 2},
     'expected_observation': {'nurses': 6, 'doctors': 2}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc39_r19(app_runner):
    """TC39 [Validation]: Compare a ward view against a known roster with eight assigned staff and a required minimum of ten."""
    case = {'test_id': 'TC39',
     'req_id': 'R19',
     'test_type': 'Validation',
     'scenario': 'Compare a ward view against a known roster with eight assigned staff and a '
                 'required minimum of ten.',
     'expected_outcome': 'Ward staffing display shows eight assigned against ten required and '
                         'an identifiable shortage of two if shortage indicators are '
                         'implemented.',
     'given': {'ward': 'ED', 'assigned': 8, 'required': 10},
     'expected_observation': {'assigned_count': 8, 'required_count': 10}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc40_r19(app_runner):
    """TC40 [Validation]: Open a ward view with ten assigned qualified staff against a requirement of ten for the selected shift."""
    case = {'test_id': 'TC40',
     'req_id': 'R19',
     'test_type': 'Validation',
     'scenario': 'Open a ward view with ten assigned qualified staff against a requirement of '
                 'ten for the selected shift.',
     'expected_outcome': 'Displayed counts reflect ten assigned and ten required; no staffing '
                         'shortfall is shown.',
     'given': {'ward': 'ED', 'assigned': 10, 'required': 10},
     'expected_observation': {'assigned_count': 10, 'required_count': 10, 'shortage': 0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc41_r19(app_runner):
    """TC41 [Validation]: Open a ward view with twelve assigned staff against a requirement of ten for the selected shift."""
    case = {'test_id': 'TC41',
     'req_id': 'R19',
     'test_type': 'Validation',
     'scenario': 'Open a ward view with twelve assigned staff against a requirement of ten for '
                 'the selected shift.',
     'expected_outcome': 'Displayed counts accurately show twelve assigned and ten required; '
                         'surplus is two if displayed.',
     'given': {'ward': 'ED', 'assigned': 12, 'required': 10},
     'expected_observation': {'assigned_count': 12, 'required_count': 10}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc42_r19(app_runner):
    """TC42 [Functional]: Switch the visualisation filter from ED to ICU for a period with different staffing values."""
    case = {'test_id': 'TC42',
     'req_id': 'R19',
     'test_type': 'Functional',
     'scenario': 'Switch the visualisation filter from ED to ICU for a period with different '
                 'staffing values.',
     'expected_outcome': 'Ward visualisation updates to ICU data instead of retaining ED '
                         'counts.',
     'given': {'wards': ['ED', 'ICU'], 'different_staff_counts': True},
     'expected_observation': {'ward_filter_changes_data': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc43_r19(app_runner):
    """TC43 [Edge]: Open a ward resource view for a shift with no assigned staff."""
    case = {'test_id': 'TC43',
     'req_id': 'R19',
     'test_type': 'Edge',
     'scenario': 'Open a ward resource view for a shift with no assigned staff.',
     'expected_outcome': 'View shows zero assigned or a clear empty state without crashing.',
     'given': {'ward': 'ED', 'assigned': 0},
     'expected_observation': {'assigned_count': 0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc44_r19(app_runner):
    """TC44 [Validation]: Change two staff assignments from Ward A to Ward B in a draft roster for a specific shift and refresh both ward views."""
    case = {'test_id': 'TC44',
     'req_id': 'R19',
     'test_type': 'Validation',
     'scenario': 'Change two staff assignments from Ward A to Ward B in a draft roster for a '
                 'specific shift and refresh both ward views.',
     'expected_outcome': 'For that shift, Ward A count decreases by two and Ward B increases '
                         'by two, matching the edited roster.',
     'given': {'source_ward': 'Ward A',
               'target_ward': 'Ward B',
               'staff_count_to_transfer': 2,
               'draft': True},
     'expected_observation': {'ward_a_count_change': -2, 'ward_b_count_change': 2}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc45_r19(app_runner):
    """TC45 [Validation]: Compare ward visualisations with a known test roster containing assigned and unavailable staff."""
    case = {'test_id': 'TC45',
     'req_id': 'R19',
     'test_type': 'Validation',
     'scenario': 'Compare ward visualisations with a known test roster containing assigned and '
                 'unavailable staff.',
     'expected_outcome': 'Assigned staff totals match the selected roster and unavailable '
                         'staff are not counted as assigned to the shift.',
     'given': {'ward': 'ED',
               'includes_unavailable_staff': True,
               'assigned_and_unavailable_distinct': True},
     'expected_observation': {'matches_seed_roster': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc66_r19(app_runner):
    """TC66 [Edge]: View a ward with exactly one required qualified staff member and exactly one assigned."""
    case = {'test_id': 'TC66',
     'req_id': 'R19',
     'test_type': 'Edge',
     'scenario': 'View a ward with exactly one required qualified staff member and exactly one '
                 'assigned.',
     'expected_outcome': 'The resource view reports coverage as sufficient, not a shortage or '
                         'surplus.',
     'given': {'ward': 'ICU', 'assigned': 1, 'required': 1},
     'expected_observation': {'assigned_count': 1, 'required_count': 1, 'shortage': 0}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc67_r19(app_runner):
    """TC67 [Negative]: Request a resource visualisation for a nonexistent ward."""
    case = {'test_id': 'TC67',
     'req_id': 'R19',
     'test_type': 'Negative',
     'scenario': 'Request a resource visualisation for a nonexistent ward.',
     'expected_outcome': 'An invalid ward is rejected or clearly reported as unavailable; '
                         'unrelated ward data is not displayed.',
     'given': {'ward': 'NONEXISTENT_WARD'},
     'expected_observation': {'found': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc68_r19(app_runner):
    """TC68 [Edge]: View the same ward immediately before and after a shift boundary when staffing levels change."""
    case = {'test_id': 'TC68',
     'req_id': 'R19',
     'test_type': 'Edge',
     'scenario': 'View the same ward immediately before and after a shift boundary when '
                 'staffing levels change.',
     'expected_outcome': 'The ward view shows the correct staffing count and requirement for '
                         'each selected shift, without mixing them.',
     'given': {'ward': 'ED',
               'shift_before_end': '2026-12-11T14:00',
               'shift_after_start': '2026-12-11T14:00'},
     'expected_observation': {'correct_shift_boundary_counts': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc69_r19(app_runner):
    """TC69 [Negative]: Try filtering a resource view to a date range where no roster exists."""
    case = {'test_id': 'TC69',
     'req_id': 'R19',
     'test_type': 'Negative',
     'scenario': 'Try filtering a resource view to a date range where no roster exists.',
     'expected_outcome': 'The view indicates missing/no roster data rather than inventing '
                         'staffing, shortages or availability.',
     'given': {'ward': 'ED',
               'roster_exists': False,
               'start': '2027-06-01',
               'end': '2027-06-07'},
     'expected_observation': {'roster_found': False}}
    observed = app_runner(case)
    assert_observation(case, observed)
