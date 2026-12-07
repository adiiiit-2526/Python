# | Property                      | Explanation                                               | Example                                 |
# | ----------------------------- | --------------------------------------------------------- | --------------------------------------- |
# | **1. Key-Value pairs**        | Data is stored as `key: value`                            | `"name": "Rahul"`                       |
# | **2. Mutable**                | We can change, add, or remove items                       | `student["age"] = 21`                   |
# | **3. Keys are unique**        | A dictionary cannot have duplicate keys                   | `"age": 20, "age": 21` → only one `age` |
# | **4. Values can repeat**      | Different keys can have the same value                    | `"Maths": 90, "CS": 90`                 |
# | **5. Ordered**                | Maintains insertion order in modern Python                | Items appear in the order added         |
# | **6. Keys must be immutable** | Keys can be strings, numbers, tuples, etc.                | `"name"`, `10`, `(1,2)`                 |
# | **7. Values can be any type** | Values can be numbers, strings, lists, dictionaries, etc. | `"marks": [80,90]`                      |
# | **8. No indexing**            | We access values using keys, not positions                | `student["name"]`                       |
# | **9. Dynamic size**           | Can grow or shrink during execution                       | `student["city"] = "Delhi"`             |
# | **10. Can be nested**         | A dictionary can contain another dictionary               | `{"student": {"name": "Rahul"}}`        |

marks={
    "Harry":45,
    "Aditya":55,
    "list":[223,56,77],
    "Ajjub":0,
    0:"Amiit",
}
# d={ }   this create a empty dictionary


print(marks,type(marks))
