"""R10 black-box acceptance cases — each Excel TC is its own pytest function.

These are test designs prepared before application implementation.
The adapter is responsible for applying the input and reading observable results.
"""

from common import assert_observation


def test_tc22_r10(app_runner):
    """TC22 [Functional]: Open the cross-ward availability view while Ward B has three available staff in the selected shift."""
    case = {'test_id': 'TC22',
     'req_id': 'R10',
     'test_type': 'Functional',
     'scenario': 'Open the cross-ward availability view while Ward B has three available staff '
                 'in the selected shift.',
     'expected_outcome': 'View shows the three eligible, available Ward B staff for that '
                         'shift.',
     'given': {'target_ward': 'ED',
               'source_ward': 'Ward B',
               'candidate_ids': ['S021', 'S022', 'S023'],
               'all_eligible': True},
     'expected_observation': {'eligible_staff_ids': ['S021', 'S022', 'S023']}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc23_r10(app_runner):
    """TC23 [Validation]: Select a shift during which a Ward B nurse is on approved leave."""
    case = {'test_id': 'TC23',
     'req_id': 'R10',
     'test_type': 'Validation',
     'scenario': 'Select a shift during which a Ward B nurse is on approved leave.',
     'expected_outcome': 'Nurse is not shown as available for cross-ward duty on the affected '
                         'shift.',
     'given': {'candidate_id': 'S021',
               'source_ward': 'Ward B',
               'approved_leave_on_requested_shift': True},
     'expected_observation': {'leave_staff_eligible': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc24_r10(app_runner):
    """TC24 [Validation]: Filter a cross-ward view for ICU-qualified nurses while other available nurses lack the required qualification."""
    case = {'test_id': 'TC24',
     'req_id': 'R10',
     'test_type': 'Validation',
     'scenario': 'Filter a cross-ward view for ICU-qualified nurses while other available '
                 'nurses lack the required qualification.',
     'expected_outcome': 'Only staff satisfying the selected ICU qualification requirement '
                         'appear as suitable.',
     'given': {'target_ward': 'ICU',
               'required_qualification': 'ICU',
               'mix_of_qualified_and_unqualified': True},
     'expected_observation': {'only_icu_qualified': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc25_r10(app_runner):
    """TC25 [Validation]: View cross-ward availability for a nurse whose additional assignment would breach their configured weekly-hours limit."""
    case = {'test_id': 'TC25',
     'req_id': 'R10',
     'test_type': 'Validation',
     'scenario': 'View cross-ward availability for a nurse whose additional assignment would '
                 'breach their configured weekly-hours limit.',
     'expected_outcome': 'Nurse is not presented as eligible for an additional shift that '
                         'breaches the configured rule.',
     'given': {'staff_id': 'S021',
               'weekly_hours': 42,
               'additional_hours': 7,
               'weekly_limit': 42},
     'expected_observation': {'over_limit_staff_eligible': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc26_r10(app_runner):
    """TC26 [Edge]: Request available staff for a shift with no eligible staff in other wards."""
    case = {'test_id': 'TC26',
     'req_id': 'R10',
     'test_type': 'Edge',
     'scenario': 'Request available staff for a shift with no eligible staff in other wards.',
     'expected_outcome': 'View clearly indicates that no suitable staff are available.',
     'given': {'eligible_candidates': [], 'requested_shift': '2026-12-11/Pagi'},
     'expected_observation': {'eligible_staff_ids': []}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc27_r10(app_runner):
    """TC27 [Functional]: Select Ward B in the cross-ward availability view with staff in Wards A, B and C."""
    case = {'test_id': 'TC27',
     'req_id': 'R10',
     'test_type': 'Functional',
     'scenario': 'Select Ward B in the cross-ward availability view with staff in Wards A, B '
                 'and C.',
     'expected_outcome': 'Ward-filtered results show the relevant Ward B entries, without '
                         'unrelated wards.',
     'given': {'source_ward_filter': 'Ward B', 'source_wards': ['Ward A', 'Ward B', 'Ward C']},
     'expected_observation': {'only_selected_ward': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc28_r10(app_runner):
    """TC28 [Validation]: Check whether transferring the last required qualified nurse from Ward B would take Ward B below its minimum shift cover"""
    case = {'test_id': 'TC28',
     'req_id': 'R10',
     'test_type': 'Validation',
     'scenario': 'Check whether transferring the last required qualified nurse from Ward B '
                 'would take Ward B below its minimum shift coverage.',
     'expected_outcome': 'Staff is not shown as available for reassignment if removal would '
                         'violate Ward B minimum coverage.',
     'given': {'source_ward': 'Ward B',
               'qualified_assigned': 4,
               'minimum_required': 4,
               'requested_transfer_count': 1},
     'expected_observation': {'last_required_nurse_eligible': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc29_r10(app_runner):
    """TC29 [Validation]: Assign a previously available nurse to a conflicting shift, then refresh the cross-ward view."""
    case = {'test_id': 'TC29',
     'req_id': 'R10',
     'test_type': 'Validation',
     'scenario': 'Assign a previously available nurse to a conflicting shift, then refresh the '
                 'cross-ward view.',
     'expected_outcome': 'Nurse no longer appears available for the same overlapping shift.',
     'given': {'candidate_id': 'S021', 'existing_conflicting_shift': True},
     'expected_observation': {'newly_assigned_staff_eligible': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc58_r10(app_runner):
    """TC58 [Edge]: Check cross-ward availability for a staff member whose previous shift ends exactly at the configurable minimum rest boun"""
    case = {'test_id': 'TC58',
     'req_id': 'R10',
     'test_type': 'Edge',
     'scenario': 'Check cross-ward availability for a staff member whose previous shift ends '
                 'exactly at the configurable minimum rest boundary.',
     'expected_outcome': 'Eligibility matches the configured minimum rest requirement, '
                         'including the exact boundary.',
     'given': {'staff_id': 'S001',
               'previous_shift_end': '2026-12-11T08:00',
               'requested_start': '2026-12-11T19:00',
               'minimum_rest_hours': 11},
     'expected_observation': {'respects_min_rest_at_boundary': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc59_r10(app_runner):
    """TC59 [Negative]: Select an invalid/nonexistent target ward in the cross-ward availability interface, if direct ward selection is supporte"""
    case = {'test_id': 'TC59',
     'req_id': 'R10',
     'test_type': 'Negative',
     'scenario': 'Select an invalid/nonexistent target ward in the cross-ward availability '
                 'interface, if direct ward selection is supported.',
     'expected_outcome': 'The system rejects the unknown ward and does not display unrelated '
                         'staff.',
     'given': {'target_ward': 'NONEXISTENT_WARD'},
     'expected_observation': {'accepted': False}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc60_r10(app_runner):
    """TC60 [Edge]: Check a nurse assigned to a shift that ends at the requested shift's start time."""
    case = {'test_id': 'TC60',
     'req_id': 'R10',
     'test_type': 'Edge',
     'scenario': "Check a nurse assigned to a shift that ends at the requested shift's start "
                 'time.',
     'expected_outcome': 'The nurse is only shown as eligible when the configured rest and '
                         'other scheduling constraints are satisfied.',
     'given': {'staff_id': 'S001',
               'previous_shift_end': '2026-12-11T14:00',
               'requested_start': '2026-12-11T14:00',
               'minimum_rest_hours': 11},
     'expected_observation': {'respects_min_rest': True}}
    observed = app_runner(case)
    assert_observation(case, observed)


def test_tc61_r10(app_runner):
    """TC61 [Negative]: Check staff already reserved for the requested shift in another ward."""
    case = {'test_id': 'TC61',
     'req_id': 'R10',
     'test_type': 'Negative',
     'scenario': 'Check staff already reserved for the requested shift in another ward.',
     'expected_outcome': 'Reserved staff are not misleadingly shown as freely available for a '
                         'conflicting assignment.',
     'given': {'staff_id': 'S001', 'reserved_for_requested_shift': True},
     'expected_observation': {'reserved_staff_eligible': False}}
    observed = app_runner(case)
    assert_observation(case, observed)
