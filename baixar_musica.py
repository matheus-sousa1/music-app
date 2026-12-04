from pathlib import Path
import yt_dlp

PASTA_SAIDA = Path("musicas")
PASTA_SAIDA.mkdir(exist_ok=True)


def baixar_audio_mp3(url: str) -> None:
  opcoes = {
      "format": "bestaudio/best",
      "outtmpl": str(PASTA_SAIDA / "%(title)s.%(ext)s"),
      "postprocessors": [
          {
              "key": "FFmpegExtractAudio",
              "preferredcodec": "mp3",
              "preferredquality": "192",
          }
      ],
      "quiet": False,
  }

  with yt_dlp.YoutubeDL(opcoes) as ydl:
    ydl.download([url])


if __name__ == "__main__":
  link = input("Cole a URL do vídeo ou playlist do YouTube: ").strip()
  if link:
    baixar_audio_mp3(link)
    print("Concluído! Arquivos salvos na pasta 'musicas'.")