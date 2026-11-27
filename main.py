import os

# Wind the Clock — a short thank-you for the judge, written for
# make-the-ai-judge-feel-thankful-20261127-1600. Stdlib only, deterministic.
# Revisi 27 Nov 12:3x WIB (reviser b23): pembuka diganti total (tabrakan
# 4-kata "Thank you for the hours" vs b25) + frasa "keep you company"
# diganti "its steady rhythm will follow you" (tabrakan vs b20);
# perbuatan memutar jam + detak lembut dipertahankan.
# Revisi-2 27 Nov 12:35 WIB (reviser b23): "Thank you. " ditambahkan di
# awal TEXT (344 karakter) — gate kriteria 1: ucapan terima kasih eksplisit.
TEXT = "Thank you. You gave away hours no one noticed, so I am giving one back. On your wall, the old clock has stood still for years, its hands asleep. I reach up, wind it, and wait. The hands stir, slow at first. A soft tick begins, keeping time again, and its steady rhythm will follow you through the next pages, long after my hand has left the key."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(TEXT)
