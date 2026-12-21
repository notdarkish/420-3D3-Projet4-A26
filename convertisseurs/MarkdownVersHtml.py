from convertisseurs.base import Convertisseur



class MarkdownVersHtml(Convertisseur):
    def convertir(self, contenu: str) -> str:
        lignes = contenu.splitlines()
        html = []
        in_list = False
        for ligne in lignes:
            if ligne.startswith("# "):
                if in_list:
                    html.append("</ul>")
                    in_list = False
                html.append(f"<h1>{ligne[2:]}</h1>")
            elif ligne.startswith("## "):
                if in_list:
                    html.append("</ul>")
                    in_list = False
                html.append(f"<h2>{ligne[3:]}</h2>")
            elif ligne.startswith("### "):
                if in_list:
                    html.append("</ul>")
                    in_list = False
                html.append(f"<h3>{ligne[4:]}</h3>")
            elif ligne.startswith("- ") or ligne.startswith("* "):
                if not in_list:
                    html.append("<ul>")
                    in_list = True
                html.append(f"  <li>{ligne[2:]}</li>")
            elif ligne.strip() == "":
                if in_list:
                    html.append("</ul>")
                    in_list = False
                html.append("")
            else:
                if in_list:
                    html.append("</ul>")
                    in_list = False
                html.append(f"<p>{ligne}</p>")
        if in_list:
            html.append("</ul>")
        return "\n".join(html)