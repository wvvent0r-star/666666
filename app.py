import os
import sys
import webview

def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)

if __name__ == "__main__":
    html_path = resource_path(os.path.join("app", "index.html"))
    webview.create_window(
        "FYGENERATORCORE",
        url=html_path,
        width=1200,
        height=800,
        min_size=(760, 540)
    )
    webview.start()
