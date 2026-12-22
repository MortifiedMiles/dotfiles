---
paths:
  - "**/*.{c,h,asm,hdl,cmp,out}"
---

# C, assembly, and hardware description

- Compile with `-Wall -Wextra -Werror` and fix warnings rather than silencing them.
- Every `malloc` has a matching `free` on every exit path, including error paths. Check the
  return value before using the pointer.
- Bound every buffer write. `strncpy`, `snprintf`, and explicit length checks -- never
  `strcpy`, `sprintf`, or `gets`.
- Test with `-fsanitize=address,undefined` before claiming a program is correct.
- For HDL: name signals after what they carry, not where they go. Keep the test comparison
  file alongside the implementation.
- Networking code states its byte order explicitly and handles partial `read`/`write`
  returns. A `read` that returns fewer bytes than requested is normal, not an error.
