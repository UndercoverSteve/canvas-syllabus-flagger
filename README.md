# canvas-syllabus-flagger
A tool that flags incorrect/malformed syllabi. Runs a website generated with Flask.

## Roadmap
- [X] Iterate through headers of a syllabi
- [X] Flask webapp prototype
- [ ] Process all required file formats (.PDF)
- [ ] Bulk process syllabi
- [ ] Interface with Canvas API to autonomously pull syllabi

## Setup

```powershell
pip install -r requirements.txt
```

## Usage
Host the website with this command:
```powershell
python scripts/website.py
```

Then open http://127.0.0.1:5000 and upload a syllabus.

## Project layout

- `modules/required_elements.py`: list of required sections
- `scripts/txt_scan.py`: checks file for required elements
- `scripts/website.py`: the Flask website
- `example-syllabi/`: sample files for testing

## Resources
- [LC State Syllabus Resources](https://www.lcsc.edu/academic-affairs/information-for-faculty/syllabus-resources)