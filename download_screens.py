import urllib.request
import os

screens = {
    "index.html": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzAwMDY1NDU5Njg3YmU5MjkwMzM4NGMxMDZmMTZkMWNkEgsSBxDp3pyYvwYYAZIBIwoKcHJvamVjdF9pZBIVQhMxNTcwMTUxNzI4NDYyMDM0MTQy&filename=&opi=89354086",
    "calculator.html": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzAwMDY1NDU5OWJiMmVjYTMwN2M0ZDNkMzk3MWFlMzU2EgsSBxDp3pyYvwYYAZIBIwoKcHJvamVjdF9pZBIVQhMxNTcwMTUxNzI4NDYyMDM0MTQy&filename=&opi=89354086",
    "onboarding.html": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzAwMDY1NDU5NjdkNTUzMjEwNjM5NzE0OWU4Mjg1MWQ5EgsSBxDp3pyYvwYYAZIBIwoKcHJvamVjdF9pZBIVQhMxNTcwMTUxNzI4NDYyMDM0MTQy&filename=&opi=89354086",
    "feed.html": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzAwMDY1NDU5Njk0MTZmMTIwMzM4NTdiOTk4MTAyNGQ5EgsSBxDp3pyYvwYYAZIBIwoKcHJvamVjdF9pZBIVQhMxNTcwMTUxNzI4NDYyMDM0MTQy&filename=&opi=89354086",
    "dashboard.html": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzAwMDY1NDU5NjkzMmJkNjQwOTI1ZDExZDljMzNhMjFlEgsSBxDp3pyYvwYYAZIBIwoKcHJvamVjdF9pZBIVQhMxNTcwMTUxNzI4NDYyMDM0MTQy&filename=&opi=89354086",
    "requirements.txt": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzAwMDY1NDU5NjRiNjg0ZWEwMzc0YTQzMDY0MWM4NzZkEgsSBxDp3pyYvwYYAZIBIwoKcHJvamVjdF9pZBIVQhMxNTcwMTUxNzI4NDYyMDM0MTQy&filename=&opi=89354086",
    "DESIGN.md": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzAwMDY1NDU5NmIwY2NlZDQwMjBjYzE5N2I3MWJhZjNjEgsSBxDp3pyYvwYYAZIBIwoKcHJvamVjdF9pZBIVQhMxNTcwMTUxNzI4NDYyMDM0MTQy&filename=&opi=89354086"
}

output_dir = "c:\\Users\\ayush\\OneDrive\\Documents\Desktop\\Carbon Footprints"

for filename, url in screens.items():
    print(f"Downloading {filename}...")
    try:
        response = urllib.request.urlopen(url)
        content = response.read().decode('utf-8')
        # Save raw content (HTML or MD)
        filepath = os.path.join(output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Successfully saved to {filepath}")
    except Exception as e:
        print(f"Failed to download {filename}: {e}")
