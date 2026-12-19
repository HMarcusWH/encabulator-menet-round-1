# First F₃ profile attempt (failed, kept for the record)

The first launch of `code/h4_r4.py profile 3 <graph>` batched up to 4096 / (n·m) points per `applyTensorMode` call.
The tensors domain rejected the call with `invalid tensor extent`, because it allows at most 16 along any one axis.
A probe showed that an extent of 16 is accepted and 32 is not. The batch size was then capped at 16 and the jobs were
relaunched. No result depends on these logs.
