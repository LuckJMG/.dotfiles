---
name: orthodox-cpp
description: Write, review, or refactor C++ in the Orthodox C++ style, a C-like subset of C++ with no exceptions, RTTI, streams, or allocating STL, and only mature standard features. Use when the user or the project asks for Orthodox C++, "C+", C-style C++, simple C++, or C++ without the STL, exceptions, or RTTI, or when the build uses -fno-exceptions or -fno-rtti, even if the user does not name the style. Do not use for plain C or for projects that follow Modern C++ guidelines.
metadata:
  sources: '"Orthodox C++" by Branimir Karadzic, https://bkaradzic.github.io/posts/orthodoxc++/'
---

# Orthodox C++

Orthodox C++ is C with a few C++ improvements. The goals:

- A C programmer can read the code.
- The code is simple and compiles with old compilers.
- The code does not conflict with the C++ subset that other projects use.

## Rules

1. **Start with C-like C++.** Add a C++ feature only when the problem needs it. Structs with member functions, references, function overloading, and small templates are fine. Class hierarchies, policy-based design, and template-heavy APIs are not. Boost.Geometry is the counter-example.
2. **No exceptions.** Do not write `try`, `catch`, or `throw`. Return a `bool` or an error code, and give outputs through pointer parameters. Exceptions have a runtime cost and mix badly with C-style error codes.
3. **No RTTI.** Do not use `dynamic_cast` or `typeid`. If code must know a type at runtime, store an explicit `enum` type field.
4. **C headers.** Include `<stdio.h>`, `<math.h>`, `<string.h>`, `<stdint.h>`, not `<cstdio>`, `<cmath>`, `<cstring>`, `<cstdint>`. Call `printf`, not `std::printf`.
5. **No streams.** Do not use `<iostream>`, `<sstream>`, or `<fstream>`. Use the `printf` family: `printf`, `fprintf`, `snprintf`. Use `fopen` and `fread` for files.
6. **No STL that allocates.** Do not use `std::vector`, `std::string`, `std::map`, `std::unordered_map`, `std::function`, `std::shared_ptr`, or other allocating STL types. Use fixed arrays, buffers from the caller, `malloc`/`free` or the project allocator, and small project containers. The STL hides allocation and gives poor control over memory. Exception: code where memory management does not matter, such as a one-off tool or a test. Say when you use the exception.
7. **Metaprogramming only to reduce complexity.** A template for a small generic container or a `min`/`max` is fine. Type traits, SFINAE, and compile-time computation libraries are not.
8. **Operator overloading for math types.** For types like `Vec3` or `Mat4`, overload the arithmetic operators. Do not overload operators for other types.
9. **Only mature standard features.** A feature from standard C++N is safe when the current year is at least N + 5. Even then, use only the features that you need. Compilers and distributions adopt a standard slowly, and a new feature often needs the next standard to become useful (`constexpr` in C++11 became useful in C++14).
10. **No modules.** Use headers. Module binary files are not portable, the build becomes more complex, and only the newest toolchains support them reliably.

## Gotchas

- Compute the standard limit from the current date. Do not hardcode it. In 2026, C++20 is the newest permitted standard, for selected features. C++23 becomes permitted in 2028.
- Do not require a newer standard than the project already uses. If the build sets `-std=c++17`, stay inside C++17.
- If the existing code of the project breaks a rule, follow the project, and tell the user about the conflict.
- Add `-fno-exceptions -fno-rtti` (GCC, Clang) or `/EHs-c- /GR-` (MSVC) to a new build. Then the compiler enforces rules 2 and 3.
- For a new build, set `-std` to the oldest standard that compiles the code. Use a newer permitted standard only if the code needs one of its features.
- If you replace a `std::string` or `std::vector` with a fixed-size buffer, detect overflow and report an error. Do not truncate data silently.

## Example

```cpp
#include <stdio.h>
#include <stdlib.h>

struct Vec3
{
    float x, y, z;
};

inline Vec3 operator+(Vec3 a, Vec3 b) { return { a.x + b.x, a.y + b.y, a.z + b.z }; }

// Reads a whole file. Returns false on failure. The caller frees *data with free().
bool readFile(const char* path, char** data, size_t* size)
{
    FILE* file = fopen(path, "rb");
    if (file == NULL)
        return false;

    fseek(file, 0, SEEK_END);
    long length = ftell(file);
    fseek(file, 0, SEEK_SET);

    char* buffer = (char*)malloc(length + 1);
    if (buffer == NULL || fread(buffer, 1, length, file) != (size_t)length)
    {
        free(buffer);
        fclose(file);
        return false;
    }

    buffer[length] = '\0';
    fclose(file);
    *data = buffer;
    *size = (size_t)length;
    return true;
}
```
