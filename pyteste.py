from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.units import mm

# =============================
# CONFIGURAÇÃO DO ARQUIVO
# =============================

filename = "Relatorio_Final_Atividades_Extensionistas_Pedro_Henrique.pdf"

doc = SimpleDocTemplate(
    filename,
    pagesize=A4,
    rightMargin=25*mm,
    leftMargin=25*mm,
    topMargin=20*mm,
    bottomMargin=20*mm
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CenterTitle', alignment=TA_CENTER, fontSize=14, leading=16, spaceAfter=12))
styles.add(ParagraphStyle(name='Sub', alignment=TA_JUSTIFY, fontSize=12, leading=18, spaceAfter=8))
styles.add(ParagraphStyle(name='Body', alignment=TA_JUSTIFY, fontSize=12, leading=18))

story = []

# =============================
# CAPA
# =============================

story.append(Paragraph("CENTRO UNIVERSITÁRIO ANHANGUERA", styles['CenterTitle']))
story.append(Paragraph("RELATÓRIO FINAL DE ATIVIDADES EXTENSIONISTAS", styles['CenterTitle']))
story.append(Spacer(1, 20))

story.append(Paragraph("Aluno: Pedro Henrique Lima da Costa", styles['CenterTitle']))
story.append(Paragraph("RA: 2025434470", styles['CenterTitle']))
story.append(Paragraph("Curso: Ciência da Computação", styles['CenterTitle']))
story.append(Paragraph("Polo: Barra da Tijuca – Anhanguera", styles['CenterTitle']))
story.append(Paragraph("Rio de Janeiro – RJ", styles['CenterTitle']))
story.append(Paragraph("1º semestre de 2025", styles['CenterTitle']))

story.append(PageBreak())

# =============================
# FUNÇÃO PARA ADICIONAR SEÇÕES
# =============================

def add_section(title, text):
    story.append(Paragraph(f"<b>{title}</b>", styles['Sub']))
    for paragraph in text.split("\n"):
        if paragraph.strip():
            story.append(Paragraph(paragraph, styles['Body']))
            story.append(Spacer(1, 5))

# =============================
# CONTEÚDO DO RELATÓRIO
# =============================

ident_text = """Aluno: Pedro Henrique Lima da Costa
RA: 2025434470
Curso: Ciência da Computação
Polo: Barra da Tijuca – Anhanguera
Cidade/UF: Rio de Janeiro – RJ
Período: 1º semestre de 2025
Instituição Parceira: Igreja Universal – Barra da Tijuca
Atividade Desenvolvida: Aulas de tecnologia para idosos (Projeto Calebe) e capacitação em Excel para jovens (Força Jovem Universal)
Duração: 01/07/2025 a 30/11/2025
Carga Horária Total: 88 horas"""

resumo = """Este relatório apresenta as atividades extensionistas realizadas na Igreja Universal da Barra da Tijuca, envolvendo dois públicos distintos: idosos integrantes do grupo Calebe e jovens de 15 a 21 anos do programa Força Jovem Universal. O trabalho consistiu na oferta de oficinas práticas de inclusão digital e iniciação ao uso do Microsoft Excel, promovendo autonomia tecnológica e desenvolvimento de competências úteis ao cotidiano e ao mercado de trabalho. As ações ocorreram semanalmente entre julho e novembro de 2025, acumulando 88 horas de atuação direta com a comunidade."""

intro = """A tecnologia se tornou uma ferramenta indispensável tanto para convivência social quanto para oportunidades profissionais. Contudo, muitos grupos ainda encontram dificuldades para acompanhá-la, seja por questões geracionais, falta de acesso ou ausência de orientação adequada.

Diante desse cenário, as atividades extensionistas propostas buscaram aproximar a comunidade da realidade digital, utilizando o conhecimento adquirido no curso de Ciência da Computação para promover impacto social. O projeto integrou ações práticas de educação tecnológica voltadas para dois perfis com necessidades diferentes: idosos, que demandam mais acolhimento e paciência; e jovens que necessitam de instruções formais sobre ferramentas essenciais.

Assim, o projeto reforça que a tecnologia deve ser acessível a todos, e que o papel do acadêmico vai além da sala de aula, estendendo-se ao desenvolvimento comunitário."""

desenvolvimento = """As atividades foram divididas em módulos, respeitando as particularidades de cada público.

Para o grupo de idosos Calebe, o foco esteve na alfabetização digital: uso básico do celular, envio de mensagens, chamadas, segurança digital e navegação. Foram feitas demonstrações práticas e acompanhamento individual, reduzindo bloqueios emocionais causados pelo medo da tecnologia.

Para os jovens do Força Jovem Universal, o foco foi o ensino de Excel: formatação de planilhas, fórmulas básicas, tabelas, filtros e exercícios aplicados à vida real, como controle financeiro e rotina de estudos.

Os principais desafios incluíram diferenças de ritmo entre os participantes, adaptação da linguagem técnica e limitações de equipamentos. Esses desafios contribuíram para o desenvolvimento de habilidades como comunicação clara, paciência e resolução de problemas."""

resultados = """Os idosos demonstraram significativa evolução em autonomia digital e integração social através do uso do celular. Já os jovens desenvolveram competência prática em Excel, ferramenta essencial para o mercado de trabalho.

O impacto social foi evidente: redução da exclusão digital, fortalecimento de vínculos comunitários e estímulo ao aprendizado contínuo. O aluno extensionista ampliou sua visão sobre o papel social da tecnologia e da educação."""

conclusao = """O projeto atingiu seus objetivos ao promover inclusão digital e capacitação tecnológica. As atividades contribuíram para o desenvolvimento pessoal e profissional dos participantes e fortaleceram a formação cidadã e acadêmica do aluno, que aplicou conhecimentos da graduação em benefício da comunidade."""

# =============================
# ADICIONAR TODAS AS SEÇÕES
# =============================

add_section("1. Identificação", ident_text)
add_section("2. Resumo", resumo)
add_section("3. Introdução", intro)
add_section("4. Desenvolvimento", desenvolvimento)
add_section("5. Resultados e Impacto", resultados)
add_section("6. Conclusão", conclusao)

# =============================
# GERAR O PDF
# =============================

doc.build(story)

print("PDF gerado com sucesso:", filename)
