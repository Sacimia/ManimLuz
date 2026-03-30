from manim import *

class VelocidadeDaLuzTitulo(Scene):
    def construct(self):
        # Configuração de fundo escuro para efeito cósmico
        self.camera.background_color = "#000000"
        
        # Título principal com efeito de brilho
        titulo = Text("VELOCIDADE DA LUZ", 
                     font_size=72,
                     font="Arial Black",
                     gradient=(BLUE, LIGHT_BROWN, YELLOW))
        
        # Subtítulo com a notação científica
        subtitulo = MathTex("c = 299.792.458 \\, m/s", 
                          font_size=48,
                          color=YELLOW)
        subtitulo.next_to(titulo, DOWN, buff=0.8)
        
        # Efeito de raios de luz (linhas radiais)
        raios_luz = VGroup()
        for angle in range(0, 360, 30):
            raio = Line(ORIGIN, 3 * RIGHT, color=YELLOW, stroke_width=2)
            raio.rotate(angle * DEGREES)
            raio.set_opacity(0.7)
            raios_luz.add(raio)
        
        raios_luz.scale(0.5)
        raios_luz.move_to(titulo.get_center())
        
        # Animação dos raios de luz
        self.play(Create(raios_luz), run_time=1.5)
        self.wait(0.5)
        
        # Animação do título com efeito de escrita
        self.play(Write(titulo), run_time=2)
        
        # Animação do subtítulo com efeito de fade in
        self.play(FadeIn(subtitulo, shift=UP), run_time=1.5)
        
        # Efeito de brilho pulsante no título
        self.play(titulo.animate.scale(1.05).set_opacity(0.9),
                 rate_func=there_and_back,
                 run_time=1.5)
        
        # Adiciona partículas de luz (pontos brilhantes)
        particulas = VGroup()
        for _ in range(30):
            particula = Dot(radius=0.05, color=YELLOW)
            particula.move_to(titulo.get_center())
            particula.shift(
                np.random.uniform(-3, 3, 2)
            )
            particula.set_opacity(np.random.uniform(0.3, 0.8))
            particulas.add(particula)
        
        # Animação das partículas
        self.play(FadeIn(particulas, scale=0.5), run_time=1)
        
        # Movimento das partículas simulando raios de luz
        animacoes = []
        for particula in particulas:
            direcao = particula.get_center() - titulo.get_center()
            if np.linalg.norm(direcao) > 0:
                direcao = direcao / np.linalg.norm(direcao)
                animacoes.append(particula.animate.shift(direcao * 3))
        
        self.play(*animacoes, run_time=2, rate_func=rate_functions.ease_out_sine)
        
        # Fade out das partículas
        self.play(FadeOut(particulas), run_time=0.5)
        
        # Efeito final de destaque
        self.play(
            titulo.animate.scale(1.1).set_color(YELLOW),
            subtitulo.animate.set_color(WHITE),
            run_time=1.5
        )
        
        self.wait(2)
        
        # Fade out suave
        self.play(
            FadeOut(titulo),
            FadeOut(subtitulo),
            FadeOut(raios_luz),
            run_time=1.5
        )
        
        self.wait(0.5)


# Versão alternativa com animação de onda de luz
class VelocidadeDaLuzOnda(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        
        # Título principal
        titulo = Text("VELOCIDADE DA LUZ", 
                     font_size=72,
                     font="Arial Black",
                     color=BLUE)
        
        # Criando efeito de onda de luz
        onda = VGroup()
        for i in range(30):
            circulo = Circle(radius=0.5 + i*0.15, 
                           color=YELLOW, 
                           stroke_width=2)
            circulo.set_opacity(1 - i*0.03)
            onda.add(circulo)
        
        onda.move_to(titulo.get_center())
        
        # Animação da onda expansiva
        self.play(Create(onda), run_time=2)
        self.play(onda.animate.scale(3).set_opacity(0), 
                 run_time=2,
                 rate_func=rate_functions.ease_out_sine)
        
        # Aparecimento do título
        self.play(Write(titulo), run_time=1.5)
        
        # Subtítulo com a constante
        subtitulo = MathTex("\\text{Velocidade da Luz no Vácuo:}", 
                          "299.792.458", "\\, m/s",
                          font_size=36)
        subtitulo[1].set_color(YELLOW)
        subtitulo.next_to(titulo, DOWN, buff=0.8)
        
        self.play(FadeIn(subtitulo, shift=UP), run_time=1.5)
        
        # Efeito de brilho final
        self.play(
            titulo.animate.set_color(YELLOW).scale(1.05),
            subtitulo.animate.scale(1.02),
            run_time=1
        )
        
        self.wait(3)

