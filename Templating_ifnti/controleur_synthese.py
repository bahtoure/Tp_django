from os.path import dirname, abspath
from jinja2 import Environment
from latex import build_pdf

def generate_pdf_synthese(context):
    j2_env = Environment(
        variable_start_string="\VAR{",
        variable_end_string="}",
        block_start_string="\BLOCK{",
        block_end_string="}",
        comment_start_string="\COMMENT{",
        comment_end_string="}"
    )

    fichier_in = open("ifnti/synthese_eleves.tex", 'r')
    fichier_out = open("out/synthese_out.tex", 'w')

    template = fichier_in.read()
    monContext = context

    monContext["image_path"] = dirname(abspath(__file__)) + "/out/images/"

    j2_template = j2_env.from_string(template)
    fichier_out.write(j2_template.render(monContext))
    fichier_out.close()

    pdf = build_pdf(open("out/synthese_out.tex", "r"))
    pdf_path = "out/synthese_eleves.pdf"
    pdf.save_to(pdf_path)

    fichier_in.close()

    return pdf_path
