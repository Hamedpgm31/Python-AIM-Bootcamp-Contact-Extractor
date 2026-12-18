This project was developed as the final project of the AIM Academy Summer Bootcamp, instructed by [Daniyal Iranmehr](https://github.com/Daniyaliranmehr). It was completed in collaboration with [Seyed Hamed Peighambardoust](https://github.com/Hamedpgm31) and [Fatemeh Allahbakhshi](https://github.com/fatemeha82bakhshi43-design).

**Team members:** [Seyed Hamed Peighambardoust](https://github.com/Hamedpgm31), [Fatemeh Allahbakhshi](https://github.com/fatemeha82bakhshi43-design)

# Contact Extractor

A Python command-line program that finds email addresses and phone numbers in a text file.

## Features

- Extracts emails and Iranian phone numbers with regular expressions (Persian digits included).
- Prints totals and full lists.
- Saves the contacts to `output/<file name>.xlsx` without overwriting older exports.
- Removes the contacts from the text file, only after the Excel file is saved.
- Handles errors with clear messages.

Supported phone formats: `09123456789`, `+989123456789`, `989123456789`, `989123456789+`, `021-12345678`, `(021) 12345678`.

## Structure

```
src/      main.py, app.py, file_handler.py, extractor.py,
          report.py, excel_writer.py, remover.py
test/     unit tests
output/   Excel files
```

## Installation and usage

Requires Python 3.8 or newer.

```bash
pip install -r requirements.txt
python src/main.py
```

**Warning:** the input file is modified. Keep a copy if you need the original.

## Tests

```bash
python -m unittest discover -s test
```

## Example

Input (`contacts.txt`):

```
General inquiries: info@sepehrtech.com
Phone: 021-88123456
```

Output:

```
===== Contact Report =====
Emails found: 1
  1. info@sepehrtech.com
Phone numbers found: 1
  1. 021-88123456
```

The text file then contains `General inquiries: ` and `Phone: `.
