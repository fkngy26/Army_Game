import pygame
from settings import FPS

class SceneManager:
    def __init__(self):
        from scenes.home_scene import HomeScene
        self.current_scene = HomeScene(self)

    def change_scene(self, scene_name):
        if scene_name == "STRATEGY":
            from scenes.strategy_scene import StrategyScene
            self.current_scene = StrategyScene(self)
        elif scene_name == "BATTLE":
            from scenes.battle_scene import BattleScene
            self.current_scene = BattleScene(self)
        elif scene_name == "RESULT":
            from scenes.result_scene import ResultScene
            self.current_scene = ResultScene(self)
        elif scene_name == "HOME":
            from scenes.home_scene import HomeScene
            self.current_scene = HomeScene(self)

    def run(self, screen):
        clock = pygame.time.Clock()
        running = True
        while running:
            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    running = False

            self.current_scene.handle_events(events)
            self.current_scene.update()
            self.current_scene.draw(screen)

            pygame.display.flip()
            clock.tick(FPS)
        pygame.quit()
