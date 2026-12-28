# Fix the isoparametric interpolation past the end of a line element

## Proposed Changes
`CIsoparametric::LineIsoparameters` computes the weights from unsigned distances. If the target point is past the second node of the donor line, it gets the weights of its mirror image inside the element. For a line from 0 to 1 and a target at 1.1, the weights are (0.1, 0.9), which is the value at 0.9. They should be (-0.1, 1.1). Past the first node the result was already correct, so it also depended on the order of the nodes.

The signed position along the line is used now. The limits of the extrapolation are the same as before. It affects 2D interfaces with `KIND_INTERPOLATION= ISOPARAMETRIC` where the ends of the two meshes do not coincide, or on convex curved interfaces.

**Testing**
- New unit test for points inside and outside of a line in both node orders, and for the limits. It fails without the change.
- `sliding_interface/single_stage` with isoparametric interpolation gives identical output files before and after the change (serial build). Its two meshes match at the interface, so it does not use the changed weights.

## AI Declaration
- [x] I have used AI in this PR. (Claude Opus 5.6)
