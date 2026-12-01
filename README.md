# Professional Programming Structure

This section will go over how to structure code in a professional manner, as is asked by the task.

**Pytest:**
Before any actual code is written, **we must import pytest and create the necessary tests beforehand**, using the variables we created during the planning phase.
Pytest files will be created in this format:

_test_component_management.py_

(where 'component' is the name of the component you're writing for)

<a href="https://www.youtube.com/watch?v=EgpLj86ZHFQ">This is a useful guide on how to construct pytests.</a>

Each function needs **three** tests each. These are to cover:
  - Normal data (data that would pass the test)
  - Erroneous data (data that would cause an error)
  - Boundary data (data that should pass but does not meet a specific quota)

# Comment Formatting
This section contains how comments should be made when programming for this task. Please stick to this agreed upon format:

**Single-line Comments:**
```python
# Enter Comment Here (Name Of Who Added Comment)
```

**Multi-line Comments:**
```python
"""
Enter Comment Line 1
Enter Comment Line 2
...
(Name Of Who Added Comment)
"""
```

**To-do Comments:**
```python
# TODO: Enter Task To-do (Name Of Who Added Comment)
```

# Variable Naming Rules
This section contains how variables should be named when programming for this task. Please stick to these agreed-upon naming conventions:

• Use **snake_case** when naming variables

• Give variables appropriate, relevant names
