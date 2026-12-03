from app import db


def test_search_name_with_apostrophe(tmp_path):
    db_file = tmp_path / "test.db"
    db.init_db(db_file)

    db.save_document(
        "John O'Brien", "test.docx", 100,
        db_path=db_file
    )

    results = db.search_documents(
        "O'Brien", db_path=db_file
    )

    assert len(results) == 1
    assert results[0]["applicant_name"] == "John O'Brien"


def test_search_sql_injection(tmp_path):
    db_file = tmp_path / "test.db"
    db.init_db(db_file)

    db.save_document(
        "Test Applicant", "test.docx", 100,
        db_path=db_file
    )

    results = db.search_documents(
        "' OR 1=1 --", db_path=db_file
    )

    assert results == []