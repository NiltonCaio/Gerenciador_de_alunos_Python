import unittest
# Importa as funções do arquivo principal
from gerenciador_alunos import calcular_media, verificar_aprovacao

class TestGerenciadorNotas(unittest.TestCase):

    def test_aprovacao_comum(self):
        """Testa o cenário de aprovação comum com notas limpas."""
        notas = [8.0, 7.5, 9.0]
        media = calcular_media(notas)
        self.assertAlmostEqual(media, 8.17, places=2)
        self.assertEqual(verificar_aprovacao(media), "Aprovado")

    def test_reprovacao_comum(self):
        """Testa o cenário de reprovação comum."""
        notas = [5.0, 4.0, 6.0]
        media = calcular_media(notas)
        self.assertEqual(media, 5.0)
        self.assertEqual(verificar_aprovacao(media), "Reprovado")

    def test_lista_vazia_edge_case(self):
        """Testa o comportamento limite (edge case) com uma lista de notas vazia."""
        notas_vazias = []
        media = calcular_media(notas_vazias)
        # Garante que a função trata o erro retornando zero
        self.assertEqual(media, 0)
        self.assertEqual(verificar_aprovacao(media), "Reprovado")

    def test_media_minima_zero(self):
        """Testa a estabilidade da aprovação configurando a média de corte como zero."""
        notas = [2.0, 1.0, 3.0]
        media = calcular_media(notas) # Média resulta em 2.0
        # Forçando a média mínima para 0.0, qualquer nota >= 0 deve aprovar
        situacao = verificar_aprovacao(media, media_minima=0.0)
        self.assertEqual(situacao, "Aprovado")

if __name__ == '__main__':
    unittest.main()