import argparse
from pathlib import Path

def generate_markdown_tree(root_dir: Path, output_file: Path, exclude_dirs: set, exclude_files: set, project_name: str):
    with output_file.open("w", encoding="utf-8") as f:
        f.write(f"# {project_name} - Proje Dizin Yapısı\n\n")
        f.write("Bu döküman, projenin klasör ve dosyalarını hiyerarşik olarak listeler.\n\n")
        
        def walk_tree(current_dir: Path, level: int = 0):
            # Dosya ve klasörleri al, isme göre sırala
            paths = sorted(current_dir.iterdir(), key=lambda p: (p.is_file(), p.name))
            
            for path in paths:
                indent = ' ' * 4 * level
                
                if path.is_dir():
                    if path.name not in exclude_dirs and not path.name.startswith('.'):
                        f.write(f"{indent}* **📂 {path.name}/**\n")
                        walk_tree(path, level + 1)
                else:
                    if path.name not in exclude_files and not path.name.endswith(('.pyc', '.log')):
                        f.write(f"{indent}* 📄 {path.name}\n")

        walk_tree(root_dir)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Proje dizin yapısını Markdown olarak çıkarır.")
    parser.add_argument("--dir", type=str, default=".", help="Taranacak kök dizin (varsayılan: bulunulan klasör)")
    parser.add_argument("--out", type=str, default="Project_Structure.md", help="Çıktı dosyasının adı")
    parser.add_argument("--name", type=str, default="Proje", help="Markdown başlığı için proje adı")
    
    args = parser.parse_args()

    # Yolları Path nesnesine çevir
    root_path = Path(args.dir).resolve()
    output_path = root_path / args.out

    # Dışlanacak listeler
    excluded_dirs = {'bin', 'obj', 'node_modules', 'venv', '__pycache__', 'env'}
    excluded_files = {args.out, '.env', '.DS_Store'} # Çıktı dosyasının kendisini de listeden gizle

    generate_markdown_tree(root_path, output_path, excluded_dirs, excluded_files, args.name)
    print(f"Başarılı! Tüm yapı {output_path} konumuna kaydedildi.")