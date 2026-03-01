from app.services.batch_runner import run_batch

if __name__ == "__main__":
    report = run_batch(250)
    print(report)