"""Check that Unity's inline samplers are written into the Metal programs."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from metal_samplers import inline_samplers, sampler_state

MSL = ("using namespace metal;\n"
       "fragment float4 main0(texture2d<float> t0 [[texture(0)]], sampler s0 [[sampler(0)]], "
       "sampler s1 [[sampler(1)]], sampler s10 [[sampler(10)]])\n"
       "{ return t0.sample(s0, 0) + t0.sample(s1, 0); }")
CLAMP = "s_address::clamp_to_edge, t_address::clamp_to_edge, r_address::clamp_to_edge"


class InlineSamplers(unittest.TestCase):
    def test_moves_state_into_program(self):
        out = inline_samplers(MSL, ((0, 0x55), (10, 0x155)))
        self.assertIn(f"constexpr sampler s0(filter::linear, mip_filter::nearest, {CLAMP});", out)
        self.assertIn(f"constexpr sampler s10(filter::linear, mip_filter::nearest, {CLAMP}, "
                      "compare_func::greater_equal);", out)
        self.assertNotIn("[[sampler(0)]]", out)
        self.assertNotIn("[[sampler(10)]]", out)
        # s1 belongs to a texture, so Unity still binds it.
        self.assertIn(", sampler s1 [[sampler(1)]])", out)

    def test_point_and_repeat(self):
        self.assertIn("filter::nearest", sampler_state(0x54))
        self.assertIn("s_address::repeat", sampler_state(1))

    def test_ignores_sampler_the_program_does_not_read(self):
        self.assertEqual(inline_samplers(MSL, ((5, 0x55),)), MSL)

    def test_refuses_what_it_does_not_recognize(self):
        other = MSL.replace("sampler s0 [[sampler(0)]]", "sampler s0 [[ sampler (0) ]]")
        for msl, samplers in ((other, ((0, 1),)), (MSL, ((0, 0xFF),)), (MSL, ((0, 1), (0, 0x55)))):
            with self.assertRaises(ValueError):
                inline_samplers(msl, samplers)


if __name__ == "__main__":
    unittest.main()
