# Project Understanding

1. The FastAPI /generate endpoint receives applicant data in JSON format.
2. Pydantic models validate the incoming request.
3. The validated request is converted into a Python dictionary using model_dump().
4. build_context() prepares applicant details, formatted dates, fee amounts and calculated totals.
5. render_document() uses docxtpl to fill the Word template.
6. The generated Word document is saved in the output directory.
7. save_document() stores the applicant name, file path, total amount and application date in SQLite.
8. The API returns the document ID, file path and formatted total.
9. The original design contained risks such as SQL injection, shared mutable dictionaries, filename collisions and incorrect monetary calculations.
10. Remaining risks include repeated-name file overwrites, missing authentication and mixed-currency report totals.
