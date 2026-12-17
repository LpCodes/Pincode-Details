<div align="center">

# Indian Postal PIN Code Details :postbox:

A robust, modern, and lightning-fast Python package to query and fetch detailed Indian postal PIN code information, post offices, regions, circles, and districts via reliable postal APIs.

[![PyPI - Version](https://img.shields.io/pypi/v/IndianPinCodes?style=for-the-badge&color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/IndianPinCodes/)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/IndianPinCodes?style=for-the-badge&logo=python&logoColor=white)](https://pypi.org/project/IndianPinCodes/)
[![Downloads](https://static.pepy.tech/personalized-badge/indianpincodes?period=total&units=none&left_color=grey&right_color=green&left_text=Downloads&style=for-the-badge)](https://pepy.tech/project/indianpincodes)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![GitHub last commit](https://img.shields.io/github/last-commit/LpCodes/Pincode-Details?style=for-the-badge&logo=github)](https://github.com/LpCodes/Pincode-Details)

</div>

---

## Features :sparkles:

- **Comprehensive Data**: Instantly fetches post office names, districts, states, regions, divisions, circles, and blocks.
- **Robust Error Handling**: Handles network timeouts, invalid pincodes, and unexpected API payloads gracefully.
- **Type-Hinted**: Fully typed functions for seamless integration with modern IDEs and type checkers (`mypy`).
- **Zero Heavy Dependencies**: Relies solely on the reliable `requests` library.

---

## Installation :computer:

Install the package cleanly using pip:

```bash
pip install IndianPinCodes
```

---

## Usage / Examples :bulb:

```python
from IndianPinCodes import getpin

# Fetch information using an integer or string pincode
post_offices = getpin(110001)

if post_offices:
    for office in post_offices:
        print(f"Name: {office.get('Name')}")
        print(f"District: {office.get('District')}")
        print(f"State: {office.get('State')}")
        print("-" * 30)
```

### Output Example:
```text
Name --> Supreme Court
Region --> Delhi
District --> Central Delhi
Division --> New Delhi Central
Block --> New Delhi
Circle --> Delhi
State --> Delhi
------------------------------
```

---

## API Reference :bookmark_tabs:

### `getpin(pincode: int | str) -> Optional[List[Dict[str, Any]]]`

- **Parameters**: `pincode` (int or string representing the 6-digit Indian postal pin code)
- **Returns**: A list of dictionaries containing post office details matching the PIN code, or `None` if invalid/not found.

---

## Author :busts_in_silhouette:

- **LpCodes** - [GitHub Profile](https://github.com/LpCodes)

---

## License :page_facing_up:

This project is licensed under the terms of the [MIT License](https://choosealicense.com/licenses/mit/).

---

## Contributing :raised_hands:

Contributions, issues, and feature requests are welcome! Feel free to check out the [issues page](https://github.com/LpCodes/Pincode-Details/issues).
