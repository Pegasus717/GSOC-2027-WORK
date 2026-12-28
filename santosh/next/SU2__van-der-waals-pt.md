# Fix the state from pressure and temperature of the van der Waals gas

## Proposed Changes
`CVanDerWaalsGas::SetTDState_PT` only accepts compressibility factors up to 1.01 and otherwise keeps the previous one. Above that, the density does not match the requested pressure. For nitrogen at 300 bar and 300 K (Z = 1.12) the resulting pressure is 362 bar.

It can also stop on a non-physical root, or run out of its 20 iterations when it starts from a dense state.

All physical roots are accepted now. If the iteration does not converge, or ends on a non-physical root, it starts again from the outer side of a root. This is the approach of #3144 for the Peng-Robinson model. I raised the limit to 50 iterations because the steps are damped by 0.7.

**Testing**
- Two new unit tests, for Z above 1 and for light states after a dense one. Both fail without the change.
- 900000 random pairs of states for nitrogen, CO2 and MDM (0.01 to 32 times the critical pressure, 0.85 to 4.85 times the critical temperature): the resulting pressure was wrong for 28.9 % before and for none after the change.
- `edge_VW` gives identical output files before and after the change (serial build).

## Related Work
#3144 fixed the same function of the Peng-Robinson model.

## AI Declaration
- [x] I have used AI in this PR. (Claude Opus 5.6)
