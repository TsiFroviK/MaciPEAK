"""Declare Unity's inline samplers in the Metal program that reads them.

A sampler such as sampler_LinearClamp belongs to no texture. Unity's D3D11 player
binds it from the shader metadata. With these programs, the Metal player of 6000.3.15f1
was observed not to: the slot keeps the sampler of an earlier draw, or nothing. Metal can hold it in the program.
"""

import re

FILTERS = {0: "filter::nearest", 1: "filter::linear", 2: "filter::linear"}
ADDRESSES = {0: "repeat", 1: "clamp_to_edge"}


def common_samplers(group):
    return tuple((item["bindPoint"], item["sampler"]) for item in group.get("m_Samplers", ()))


def sampler_state(encoded):
    """Bits 0-1 filter, 2-7 wrap of u, v and w, 8 depth comparison."""
    wraps = [encoded >> shift & 3 for shift in (2, 4, 6)]
    if encoded >> 9 or encoded & 3 not in FILTERS or any(w not in ADDRESSES for w in wraps):
        raise ValueError(f"unsupported inline sampler state {encoded:#x}")
    state = [FILTERS[encoded & 3], "mip_filter::" + ("linear" if encoded & 3 == 2 else "nearest")]
    state += [f"{axis}_address::{ADDRESSES[wrap]}" for axis, wrap in zip("str", wraps)]
    if encoded >> 8:
        # Unity 6 uses a reversed depth buffer on both D3D11 and Metal.
        state.append("compare_func::greater_equal")
    return ", ".join(state)


def inline_samplers(msl, samplers):
    samplers = set(samplers)
    if len({slot for slot, _ in samplers}) != len(samplers):
        raise ValueError("two inline samplers share one slot")
    declarations = []
    for slot, encoded in sorted(samplers):
        found = re.findall(rf", sampler (\w+) \[\[sampler\({slot}\)\]\]", msl)
        if not found:
            if re.search(rf"\[\[\s*sampler\s*\(\s*{slot}\s*\)", msl):
                raise ValueError(f"unrecognized declaration of inline sampler {slot}")
            continue  # Shared metadata can list a sampler this variant does not read.
        if len(found) != 1:
            raise ValueError(f"unexpected declaration of inline sampler {slot}")
        msl = msl.replace(f", sampler {found[0]} [[sampler({slot})]]", "", 1)
        declarations.append(f"constexpr sampler {found[0]}({sampler_state(encoded)});")
    if not declarations:
        return msl
    if "using namespace metal;" not in msl:
        raise ValueError("unexpected Metal program preamble")
    return msl.replace("using namespace metal;", "using namespace metal;\n" + "\n".join(declarations), 1)
