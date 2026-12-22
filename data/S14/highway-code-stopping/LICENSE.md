# Licence of the data

The numbers come from the diagram "Typical stopping distances" of The Highway Code, Rule 126, published by the Department for Transport on GOV.UK. The Highway Code is Crown copyright. GOV.UK publishes it under the Open Government Licence v3.0 (https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), which allows copying, publication and adaptation, also for commercial use, with an acknowledgement of the source.

- The extract in `extract/` holds the distances, the speeds and the car lengths of the diagram, typed by hand. It does not hold the diagram itself. The repository does not hold the PDF. `fetch.py` downloads it to a cache outside the repository.
- The acknowledgement that the licence asks for: "Contains public sector information licensed under the Open Government Licence v3.0", with the source as CITATION.md gives it.
- The processing in `fetch.py` is under the code licence of this repository (LICENSE-CODE).
