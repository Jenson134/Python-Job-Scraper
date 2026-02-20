from WebScraper import WebScraper
from DataBaseHandler import DataBaseHandler
from flask import Flask, jsonify, request

app = Flask(__name__)

Scraper = WebScraper()
Handler = DataBaseHandler()

@app.route('/api/jobs', methods=['GET'])
def get_all_jobs():
    """
    GET /api/jobs
    Optional filtering:
        /api/jobs?title=Developer
    """

    title = request.args.get("title")

    Handler.connect_db()

    if title:
        Handler.cursor.execute(
            "SELECT * FROM jobs WHERE job_title LIKE ?;",
            (f"%{title}%",)
        )
    else:
        Handler.cursor.execute("SELECT * FROM jobs;")

    rows = Handler.cursor.fetchall()
    Handler.db.close()

    jobs = [
        {
            "id": row[0],
            "job_title": row[1],
            "company_name": row[2],
            "location": row[3],
            "date_posted": row[4],
            "tags": row[5]
        }
        for row in rows
    ]

    return jsonify(jobs), 200


@app.route('/api/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    """
    GET /api/jobs/<id>
    """

    Handler.connect_db()
    Handler.cursor.execute(
        "SELECT * FROM jobs WHERE id = ?;",
        (job_id,)
    )
    row = Handler.cursor.fetchone()
    Handler.db.close()

    if not row:
        return jsonify({"error": "Job not found"}), 404

    job = {
        "id": row[0],
        "job_title": row[1],
        "company_name": row[2],
        "location": row[3],
        "date_posted": row[4],
        "tags": row[5]
    }

    return jsonify(job), 200


@app.route('/api/scrape', methods=['POST'])
def scrape_jobs():
    """
    POST /api/scrape
    Triggers scraping manually.
    """

    try:
        jobs_dict = Scraper.filter_data()
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 500

    Handler.connect_db()
    Handler.insert_scraped_data(jobs_dict)
    Handler.db.close()

    return jsonify({"message": "Scraping complete"}), 200

@app.route("/api/delete", methods=['POST'])
def delete_all():
    """
    POST /api/delete
    deletes all records
    """

    Handler.connect_db()
    Handler.cursor.execute(
        "DELETE FROM jobs;"
    )
    Handler.db.commit()
    Handler.db.close()
    return jsonify({"message": "Deletion complete"}), 200

@app.route("/api/delete/<int:job_id>", methods=['POST'])
def delete_job(job_id):
    """
    POST /api/delete/<id>
    """

    Handler.connect_db()
    Handler.cursor.execute(
        "DELETE FROM jobs WHERE id = ?",
        (job_id,)
    )
    Handler.db.commit()
    Handler.db.close()
    return jsonify({"message": "Record was deleted"}), 200


@app.route('/')
def home():
    """
    Display possible endpoints
    """

    return jsonify({
        "service": "Jobs API",
        "available_endpoints": [
            "GET /api/jobs",
            "GET /api/jobs/<id>",
            "POST /api/scrape", 
            "POST /api/delete",
            "POST /api/delete/<id>"
        ]
    }), 200


if __name__ == "__main__":
    app.run()
