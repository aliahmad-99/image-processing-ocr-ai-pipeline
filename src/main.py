import processor
from gui import App

def main():
    app = App(processor.Processor())
    app.run()


if __name__ == '__main__':
    main()
