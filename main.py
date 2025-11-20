from orchestrator import Orchestrator

FILE_PATH = "./data/banco.RData"

def main():
    orquestrador = Orchestrator(FILE_PATH)
    orquestrador.execute_pipeline()

if __name__ == "__main__":
    main()