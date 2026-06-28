import pygame
import random
import sys
import os
import time
from pygame.locals import *


width, height = 700, 500
back = pygame.image.load(os.path.join(os.getcwd(), 'game_process_data', 'road.jpg'))
fps = 40
c_car = 13
step = 5
count = 1
curbLeft = pygame.image.load(os.path.join(os.getcwd(), 'game_process_data', 'left.jpg'))
curbRight = pygame.image.load(os.path.join(os.getcwd(), 'game_process_data', 'right1.jpg'))


class Achievements_menu(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = pygame.image.load(os.path.join(os.getcwd(), 'achievements', 'menu.jpg'))
        self.rect = self.image.get_rect()


def collide(playerRect, barrier):
    for el in barrier:
        if playerRect.colliderect(el['rect']):
            return True
    return False


def load_image(name, colorkey=None, dir='garage_data'):
    fullname = os.path.join(dir, name)
    # если файл не существует, то выходим
    if not os.path.isfile(fullname):
        print(f"Файл с изображением '{fullname}' не найден")
        sys.exit()
    image = pygame.image.load(fullname)
    if colorkey is not None:
        image = image.convert()
        if colorkey == -1:
            colorkey = image.get_at((0, 0))
        image.set_colorkey(colorkey)
    else:
        image = image.convert_alpha()
    return image


# Спрайт кнопки "Назад"
class Exit_btn(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = load_image('back.png')
        self.rect = self.image.get_rect()


class Galka(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = pygame.image.load(os.path.join(os.getcwd(), 'achievements', 'galka.png'))
        self.rect = self.image.get_rect()


class Ne_galka(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = pygame.image.load(os.path.join(os.getcwd(), 'achievements', 'ne_galka.png'))
        self.rect = self.image.get_rect()


# Спрайт машинки в гараже
class CarIconInGarage(pygame.sprite.Sprite):
    def __init__(self, number, x, y):
        super().__init__(all_sprites)
        self.frames = []
        sheet = load_image('pixel_cars.png', -1)

        self.cut_sheet(sheet, 10, 1)
        self.cur_frame = number
        self.image = self.frames[self.cur_frame]
        self.rect = self.image.get_rect()
        self.rect = self.rect.move(x, y)

    def cut_sheet(self, sheet, columns, rows):
        self.rect = pygame.Rect(0, 0, sheet.get_width() // columns,
                                sheet.get_height() // rows)
        for j in range(rows):
            for i in range(columns):
                frame_location = (self.rect.w * i, self.rect.h * j)
                self.frames.append(sheet.subsurface(pygame.Rect(
                    frame_location, self.rect.size)))


# Спрайт фона гаража
class Garage(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = load_image('garage.jpg')
        self.rect = self.image.get_rect()


# Спрайт заголовка гаража
class GarageTitle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = load_image('garage_title.jpg')
        self.rect = self.image.get_rect()
        self.rect = self.rect.move(100, 100)


# Спрайт дощечки под машиной
class Wood(pygame.sprite.Sprite):
    def __init__(self, x, y, chosen=0):
        super().__init__(all_sprites)
        if chosen:
            self.image = load_image('dark_wood.jpg')
        else:
            self.image = load_image('bright_wood.jpg')
        self.rect = self.image.get_rect()
        self.rect = self.rect.move(x, y)


class MainMenu(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = load_image('main_menu_font.jpg', dir='main_menu_data')
        self.rect = self.image.get_rect()
        self.image.blit(load_image('start_btn0.jpg', dir='main_menu_data'), (12, 621))
        self.image.blit(load_image('achievements0.jpg', dir='main_menu_data'), (180, 620))
        self.image.blit(load_image('btn_choose1.jpg', dir='main_menu_data'), (358, 620))

    def blit(self, other, dest):
        self.image.blit(other, dest)


# Рисует машинку и крутит её
class Car(pygame.sprite.Sprite):
    def __init__(self, number, x, y):
        super().__init__(all_sprites)
        self.position = 1
        self.number = number
        self.image = load_image(f'car{self.number}{self.position}.png', -1, dir='cars_animation')
        self.rect = self.image.get_rect()
        self.rect = self.rect.move(x, y)

    def move(self):
        self.position = (self.position + 1) % 3
        self.image = load_image(f'car{self.number}{self.position}.png', -1, dir='cars_animation')


# Рисует гараж
def draw_garage(chosen_car_number):
    Garage()
    GarageTitle()
    cars_li = [[], []]
    for i in range(2):
        for j in range(5):
            if j + 5 * i != chosen_car_number:
                Wood(25 + 100 * j, 300 + 150 * i)
            else:
                Wood(25 + 100 * j, 300 + 150 * i, 1)
            cars_li[i].append(Car(j + 5 * i, 25 + 100 * j, 300 + 150 * i))
    Exit_btn()
    return cars_li


# По координатам клика меняет номер выбранной пользователем машинки
def check_car_click(current_number, x, y):
    for i in range(5):
        if x in range(25 + 100 * i, 86 + 100 * i) and y in range(300, 401):
            return i
    for j in range(5):
        if x in range(25 + 100 * j, 86 + 100 * j) and y in range(450, 551):
            return j + 5
    return current_number


def car_animation(x, y):
    for i in range(5):
        if x in range(25 + 100 * i, 86 + 100 * i) and y in range(300, 401):
            cars_li[0][i].move()
    for j in range(5):
        if x in range(25 + 100 * j, 86 + 100 * j) and y in range(450, 551):
            cars_li[1][j].move()


def btn_click_main_menu(x, y, event='move'):
    if event == 'move':
        if x in range(12, 135) and y in range(621, 658):  # анимация кнопки старта
            menu.blit(load_image('start_btn1.jpg', dir='main_menu_data'), (12, 621))
        else:
            menu.blit(load_image('start_btn0.jpg', dir='main_menu_data'), (12, 621))

        if x in range(180, 325) and y in range(621, 656):  # анимация кнопки достижений
            menu.blit(load_image('achievements1.jpg', dir='main_menu_data'), (180, 620))
        else:
            menu.blit(load_image('achievements0.jpg', dir='main_menu_data'), (180, 620))

        if x in range(358, 492) and y in range(620, 656):  # анимация кнопки выбора модели
            menu.blit(load_image('btn_choose0.jpg', dir='main_menu_data'), (358, 620))
        else:
            menu.blit(load_image('btn_choose1.jpg', dir='main_menu_data'), (358, 620))
        return 0
    elif event == 'click':
        if x in range(12, 135) and y in range(621, 658):  # анимация кнопки старта
            menu.blit(load_image('start_btn1.jpg', dir='main_menu_data'), (12, 621))
            return 1
        else:
            menu.blit(load_image('start_btn0.jpg', dir='main_menu_data'), (12, 621))

        if x in range(180, 325) and y in range(621, 656):  # анимация кнопки достижений
            menu.blit(load_image('achievements1.jpg', dir='main_menu_data'), (180, 620))
            return 2
        else:
            menu.blit(load_image('achievements0.jpg', dir='main_menu_data'), (180, 620))

        if x in range(358, 492) and y in range(620, 656):  # анимация кнопки выбора модели
            menu.blit(load_image('btn_choose0.jpg', dir='main_menu_data'), (358, 620))
            return 3
        else:
            menu.blit(load_image('btn_choose1.jpg', dir='main_menu_data'), (358, 620))
        return 0


class OverMenu(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__(all_sprites)
        self.image = load_image('gameover1.jpg', dir='main_menu_data')
        self.rect = self.image.get_rect()

    def blit(self, other, dest):
        self.image.blit(other, dest)


if __name__ == '__main__':
    pygame.init()
    pygame.display.set_caption('Traffic Racer')
    size = 500, 700
    screen = pygame.display.set_mode(size)
    screen.fill((0, 0, 0))
    running = True
    cars_li = [[], []]
    all_sprites = pygame.sprite.Group()
    clock = pygame.time.Clock()
    menu = MainMenu()
    current_window = 0  # 0 - главное меню, 1 - игра, 2 - достижения, 3 - гараж, 4 - конец игры
    player_car_number = 0  # переменная, в которой сохраняется номер выбранной машинки, считая с нуля
    pygame.mixer.music.load(os.path.join(os.getcwd(), 'main_menu_data', 'menu_music.mp3'))
    pygame.mixer.music.play()
    STOPPED_PLAYING = pygame.USEREVENT + 1
    pygame.mixer.music.set_endevent(STOPPED_PLAYING)
    music = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if current_window == 0:  # проверка на то, что мы в главном меню
                if event.type == pygame.MOUSEMOTION:
                    x, y = event.pos[0], event.pos[1]
                    current_window = btn_click_main_menu(x, y)
            if not music:
                pygame.mixer.music.load(os.path.join(os.getcwd(), 'main_menu_data', 'menu_music.mp3'))
                pygame.mixer.music.play()
                music = True
            if event.type == STOPPED_PLAYING:
                pygame.mixer.music.load(os.path.join(os.getcwd(), 'main_menu_data', 'menu_music.mp3'))
                pygame.mixer.music.play()
            if current_window == 1:
                first = True
                fail_count = 0
                km = 0
                a = 1   # ускорение
                pygame.mixer.music.load(os.path.join(os.getcwd(), 'game_process_data', 'game_music.mp3'))
                pygame.mixer.music.play()
                stop = False
                pygame.init()
                Clock = pygame.time.Clock()
                windowSurface = pygame.display.set_mode((width, height))

                playerImage = pygame.image.load(os.path.join(os.getcwd(), 'game_process_data',
                                                             str(player_car_number) + '.png'))
                playerImage = pygame.transform.scale(playerImage, (30, 50))
                playerRect = playerImage.get_rect()
                car2 = pygame.image.load(os.path.join(os.getcwd(), 'game_process_data', 'bluecar.jpg'))
                cars = [car2]

                pygame.display.update()
                while count > 0:
                    if stop:
                        if current_window == 4:
                            screen = pygame.display.set_mode((700, 500))
                            menu = OverMenu()
                            b = Exit_btn()
                            music = False
                            break
                        else:
                            screen = pygame.display.set_mode(size)
                            current_window = 0
                            menu = MainMenu()
                            music = False
                            break
                    other_list = []
                    playerRect.topleft = (width / 2, height - 50)
                    moveLeft = moveRight = moveUp = moveDown = False
                    other = 0
                    games = open(os.path.join(os.getcwd(), 'game_process_data', 'games.txt'), 'r')
                    lines = games.readlines()
                    quantity_games = str(len(lines))
                    if quantity_games == '0':
                        record = '0'
                    else:
                        record = str(max([float(el.split()[2]) for el in lines]))
                    games.close()
                    games = open(os.path.join(os.getcwd(), 'game_process_data', 'games.txt'), 'a')
                    if first:
                        first = False
                    else:
                        games.write('game ' + quantity_games + ': ' + str(km)[:3] + ' km' + '\n')
                        first = False
                    games.close()
                    games = open(os.path.join(os.getcwd(), 'game_process_data', 'games.txt'), 'r')
                    lines = games.readlines()
                    quantity_games = str(len(lines))
                    if quantity_games == '0':
                        record = '0'
                    else:
                        record = str(max([float(el.split()[2]) for el in lines]))
                    games.close()
                    km = 0
                    a = 1  # ускорение
                    f1 = pygame.font.Font(None, 20)
                    text2 = f1.render('Рекорд: ' + record + ' km', 1, (180, 0, 0))
                    screen.blit(text2, (570, 30))
                    pygame.display.update()

                    while True:
                        for event in pygame.event.get():
                            if event.type == QUIT:
                                pygame.quit()
                                sys.exit()
                            if event.type == STOPPED_PLAYING:
                                pygame.mixer.music.load(os.path.join(os.getcwd(),
                                                                     'game_process_data', 'game_music.mp3'))
                                pygame.mixer.music.play()
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                x, y, = event.pos[0], event.pos[1]
                                if current_window == 1 and x in range(5, 150) and y in range(3, 49):
                                    current_window = 0
                                    menu = MainMenu()
                                    stop = True
                                    break
                            if event.type == KEYDOWN:
                                if event.key == K_LEFT or event.key == K_a:
                                    moveRight, moveLeft = False, True
                                if event.key == K_RIGHT or event.key == K_d:
                                    moveLeft, moveRight = False, True
                            if event.type == KEYUP:
                                if event.key == K_ESCAPE:
                                    pygame.quit()
                                    sys.exit()
                                if event.key == K_LEFT or event.key == K_a:
                                    moveLeft = False
                                if event.key == K_RIGHT or event.key == K_d:
                                    moveRight = False
                        if stop:
                            break


                        other += 1
                        if other == c_car:
                            other = 0
                            other_size = 30
                            newBaddie = {'rect': pygame.Rect(random.randint(135, 520), other_size, 23, 47),
                                         'surface': pygame.transform.scale(random.choice(cars), (30, 50))}
                            other_list.append(newBaddie)
                            sideLeft = {'rect': pygame.Rect(0, 0, 126, 500),
                                        'surface': pygame.transform.scale(curbLeft, (126, 599))}
                            other_list.append(sideLeft)
                            sideRight = {'rect': pygame.Rect(554, 0, 800, 500),
                                         'surface': pygame.transform.scale(curbRight, (303, 599))}
                            other_list.append(sideRight)

                        if moveLeft and playerRect.left > 0:
                            playerRect.move_ip(-1 * step, 0)
                        if moveRight and playerRect.right < width:
                            playerRect.move_ip(1 * step, 0)

                        windowSurface.blit(back, (0, 0))
                        windowSurface.blit(playerImage, playerRect)
                        a *= 1.0006
                        km += (0.002 * a)

                        for el in other_list:
                            if el['rect'].top > width:
                                other_list.remove(el)
                            else:
                                el['rect'].move_ip(0, 7 * a)
                                windowSurface.blit(el['surface'], el['rect'])
                        image = load_image('back.png')
                        screen.blit(image, (0, 0))

                        f1 = pygame.font.Font(None, 20)
                        text1 = f1.render('Проехал: ' + str(km)[:3] + ' km', 1, (180, 0, 0))
                        screen.blit(text1, (570, 13))   # сколько проехал
                        text2 = f1.render('Рекорд: ' + record + ' km', 1, (180, 0, 0))
                        screen.blit(text2, (570, 30))
                        text3 = f1.render(f'Осталось жизней {3 - fail_count}', 1, (180, 0, 0))
                        screen.blit(text3, (570, 47))

                        pygame.display.update()
                        if collide(playerRect, other_list):
                            fail_count += 1
                            if fail_count == 3:
                                current_window = 4
                                stop = True
                            break
                        Clock.tick(fps)
            if current_window == 3:
                if event.type == pygame.MOUSEMOTION:
                    x, y = event.pos[0], event.pos[1]
                    car_animation(x, y)
            if current_window == 4:
                pass
            if current_window == 2:
                pass
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y, = event.pos[0], event.pos[1]
                if (current_window == 3 or current_window == 2) and x in range(5, 150) and y in range(3, 49):
                    current_window = 0
                    menu = MainMenu()
                elif current_window == 0:
                    current_window = btn_click_main_menu(x, y, 'click')
                    if current_window == 1:
                        pygame.mixer.music.pause()
                        music = False
                    elif current_window == 2:
                        menu = Achievements_menu()
                        Exit_btn()
                        games = open(os.path.join(os.getcwd(), 'game_process_data', 'games.txt'), 'r')
                        lines = games.readlines()
                        quantity_games = str(len(lines))
                        if quantity_games == '0':
                            record = '0'
                        else:
                            record = str(max([float(el.split()[2]) for el in lines]))
                        games.close()
                        games = open(os.path.join(os.getcwd(), 'game_process_data', 'games.txt'), 'a')
                        games.close()
                        games = open(os.path.join(os.getcwd(), 'game_process_data', 'games.txt'), 'r')
                        lines = games.readlines()
                        quantity_games = str(len(lines))
                        if quantity_games == '0':
                            record = '0'
                        else:
                            record = str(max([float(el.split()[2]) for el in lines]))
                        games.close()
                        record = float(record)
                        galka = pygame.image.load(os.path.join(os.getcwd(), 'achievements', 'galka.png'))   # zxc
                        if record > 1:
                            zxcq = Galka()
                            zxcq.rect = 394, 99
                        else:
                            zxcq = Ne_galka()
                            zxcq.rect = 394, 99
                        if record > 5:
                            zxcq = Galka()
                            zxcq.rect = 394, 180
                        else:
                            zxcq = Ne_galka()
                            zxcq.rect = 394, 180
                        if record > 10:
                            zxcq = Galka()
                            zxcq.rect = 410, 258
                        else:
                            zxcq = Ne_galka()
                            zxcq.rect = 410, 258
                        quantity_games = int(quantity_games) + 1
                        if quantity_games > 5:
                            zxcq = Galka()
                            zxcq.rect = 394, 345
                        else:
                            zxcq = Ne_galka()
                            zxcq.rect = 394, 345
                        if quantity_games > 10:
                            zxcq = Galka()
                            zxcq.rect = 394, 423
                        else:
                            zxcq = Ne_galka()
                            zxcq.rect = 394, 423
                        if quantity_games > 20:
                            zxcq = Galka()
                            zxcq.rect = 394, 521
                        else:
                            zxcq = Ne_galka()
                            zxcq.rect = 394, 521
                        if quantity_games > 50:
                            zxcq = Galka()
                            zxcq.rect = 394, 605
                        else:
                            zxcq = Ne_galka()
                            zxcq.rect = 394, 605
                    elif current_window == 3:
                        cars_li = draw_garage(player_car_number)
                elif current_window == 1:
                    pass
                elif current_window == 2:
                    pass
                elif current_window == 4:
                    if x in range(5, 150) and y in range(3, 49):
                        current_window = 0
                        screen = pygame.display.set_mode(size)
                        current_window = 0
                        menu = MainMenu()
                elif current_window == 3:
                    player_car_number = check_car_click(player_car_number, x, y)
                    cars_li = draw_garage(player_car_number)

                # player_car_number = check_car_click(player_car_number, x, y)
        # draw_garage(player_car_number)
        all_sprites.draw(screen)

        clock.tick(10)
        pygame.display.flip()

    pygame.quit()
