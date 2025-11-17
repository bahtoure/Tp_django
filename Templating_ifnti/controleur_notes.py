from os.path import dirname, abspath
from jinja2 import Environment
from latex import build_pdf

def generate_pdf_notes(context):
    j2_env = Environment(
        variable_start_string="\VAR{",
        variable_end_string="}",
        block_start_string="\BLOCK{",
        block_end_string="}",
        comment_start_string="\COMMENT{",
        comment_end_string="}"
    )

    # TEMPLATE POUR LES NOTES
    fichier_in = open("ifnti/liste_notes.tex", 'r')

    fichier_out = open("out/template_out.tex", 'w')
    template = fichier_in.read()

    monContext = context
    monContext["image_path"] = dirname(abspath(__file__)) + "/out/images/"

    j2_template = j2_env.from_string(template)
    fichier_out.write(j2_template.render(monContext))
    fichier_out.close()

    mon_pdf = build_pdf(open("out/template_out.tex", 'r'))
    mon_pdf.save_to("out/liste_notes.pdf")

    fichier_in.close()

    return "out/liste_notes.pdf"
