import sys
from pathlib import Path
from dotenv import load_dotenv
from src.parser import LogParser
from src.analyzer import LogAnalyzer
from src.ai_summarizer import AISummarizer
from src.reporter import HtmlReporter
from src.database import ReportDatabase

def main():
    load_dotenv()

    log_file = sys.argv[1] if len(sys.argv) > 1 else "data/sample_logs.log"

    if not Path(log_file).exists():
        print(f"File {log_file} not found. Run first: python data/generate_logs.py")
        sys.exit(1)

    print(f"[1/4] Parsing {log_file}...")
    parser = LogParser()
    entries = list(parser.parse_file(log_file))
    print(f"      Parsed {len(entries)} entries")

    print("[2/4] Analyzing...")
    analyzer = LogAnalyzer()
    result = analyzer.analyze(entries)
    print(f"      Error rate: {result.error_rate:.2%}")

    print("[3/4] AI summary...")
    try:
        summarizer = AISummarizer()
        samples = analyzer.get_problem_samples(entries)
        ai_summary = summarizer.summarize(
            samples,
            result.by_level.get("ERROR", 0),
            result.error_rate
        )
    except Exception as e:
        print(f"      AI failed: {e}")
        ai_summary = "AI analysis unavailable - check GROQ_API_KEY"

    print("[4/4] Generating report...")
    reporter = HtmlReporter()
    path = reporter.generate(result, ai_summary)

    db = ReportDatabase()
    report_id = db.save_report(
        result.total_entries,
        result.by_level.get("ERROR", 0),
        result.error_rate,
        ai_summary,
    )
    db.close()

    print(f"\nDone! Report: {path}")
    print(f"Saved in database as #{report_id}")


if __name__ == "__main__":
    main()