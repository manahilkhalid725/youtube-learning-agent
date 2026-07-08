from tools.transcript import get_transcript

url = input("Enter YouTube URL: ")

transcript = get_transcript(url)

print("\n========== TRANSCRIPT ==========\n")

print(transcript[:3000])