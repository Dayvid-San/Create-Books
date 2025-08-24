from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

def formatar_texto_para_pdf(caminho_texto, caminho_pdf):
    """
    Formata um arquivo de texto em um PDF com formatação de livro vertical.

    Args:
        caminho_texto (str): O caminho para o arquivo de texto de entrada.
        caminho_pdf (str): O caminho para o arquivo PDF de saída.
    """
    # Cria o documento PDF
    doc = SimpleDocTemplate(caminho_pdf, pagesize=letter,
                            rightMargin=inch, leftMargin=inch,
                            topMargin=inch, bottomMargin=inch)

    story = []
    
    # Obtém estilos de parágrafo padrão
    styles = getSampleStyleSheet()
    style = styles['Normal']
    
    try:
        # Lê o conteúdo do arquivo de texto
        with open(caminho_texto, 'r', encoding='utf-8') as f:
            texto = f.read()

        # Divide o texto em parágrafos e adiciona ao 'story'
        paragrafos = texto.split('\n\n')
        for paragrafo in paragrafos:
            if paragrafo.strip(): # Garante que parágrafos vazios não sejam adicionados
                story.append(Paragraph(paragrafo, style))
                story.append(Spacer(1, 0.2 * inch)) # Adiciona espaçamento entre parágrafos

        # Constrói o PDF
        doc.build(story)
        print(f"PDF '{caminho_pdf}' criado com sucesso!")

    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_texto}' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

# Nome dos arquivos de entrada e saída
arquivo_texto = "texto.txt"
arquivo_pdf = "livro.pdf"

# Executa a função
if __name__ == '__main__':
    formatar_texto_para_pdf(arquivo_texto, arquivo_pdf)