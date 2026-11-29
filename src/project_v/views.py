def _aligned_rows(table, ids):
    if not table.index.is_unique or len(ids) != len(set(ids)):
        raise ValueError("Duplicate sample ID in row selection")
    missing = set(ids).difference(table.index)
    if missing:
        raise ValueError(f"Unknown sample ID: {min(missing)}")
    return table.loc[list(ids)]


def feature_rows(dataset, ids):
    return _aligned_rows(dataset.X, ids)


def labels_for(dataset, ids):
    return _aligned_rows(dataset.y, ids)


def training_rows(dataset, ids):
    return feature_rows(dataset, ids), labels_for(dataset, ids)


def raw_party_columns(mapping, party):
    origins = dict(zip(mapping.columns, mapping.origins))
    return list(dict.fromkeys(origins[column] for column in mapping.party_columns(party)))


def raw_party_blocks(raw_rows, mapping):
    return {p: raw_rows.loc[:, raw_party_columns(mapping, p)] for p in range(mapping.spec.parties)}


def align_party_blocks(blocks, mapping, ids, *, raw=False):
    """Validate ownership and align each complete party table to the requested IDs."""
    if set(blocks) != set(range(mapping.spec.parties)):
        raise ValueError("Party blocks differ from the partition")
    aligned = {}
    for party, frame in blocks.items():
        expected = raw_party_columns(mapping, party) if raw else mapping.party_columns(party)
        if not expected or not frame.columns.is_unique or set(frame.columns) != set(expected):
            raise ValueError(f"Invalid column ownership for party {party}")
        if len(frame) != len(ids):
            raise ValueError(f"Unexpected sample count for party {party}")
        aligned[party] = _aligned_rows(frame, ids).loc[:, expected]
    return aligned


def party_blocks(prepared_rows, mapping):
    if tuple(prepared_rows.columns) != mapping.columns:
        raise ValueError("Prepared feature schema differs from the fitted partition")
    blocks = {p: prepared_rows.loc[:, mapping.party_columns(p)] for p in range(mapping.spec.parties)}
    return align_party_blocks(blocks, mapping, prepared_rows.index)
