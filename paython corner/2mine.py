from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

# basic player controller
player = FirstPersonController()
player.cursor.visible = True
player.speed = 5

# textures
grass_texture = load_texture('assets/grass_block.png')
stone_texture = load_texture('assets/stone_block.png')
brick_texture = load_texture('assets/brick_block.png')
dirt_texture = load_texture('assets/dirt_block.png')
sky_texture   = load_texture('assets/skybox.png')
arm_texture   = load_texture('assets/arm_texture.png')

block_pick = 1   # which block player is holding


class Voxel(Button):
    def __init__(self, position=(0,0,0), texture=grass_texture):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture=texture,
            color=color.color(0, 0, random.uniform(.9, 1)),
            scale=0.5
        )

    def input(self, key):
        if self.hovered:
            if key == 'left mouse down':
                voxel = Voxel(position=self.position + mouse.normal, texture=block_texture())
            if key == 'right mouse down':
                destroy(self)


def block_texture():
    if block_pick == 1: return grass_texture
    if block_pick == 2: return stone_texture
    if block_pick == 3: return brick_texture
    if block_pick == 4: return dirt_texture


# create ground
for z in range(20):
    for x in range(20):
        voxel = Voxel(position=(x,0,z))


# sky
sky = Sky(texture=sky_texture)


# arm (player hand)
arm = Entity(
    parent=camera.ui,
    model='cube',
    texture=arm_texture,
    scale=0.2,
    rotation=Vec3(150,-10,0),
    position=Vec2(0.4,-0.6)
)


def update():
    global block_pick

    # number keys switch block type
    if held_keys['1']: block_pick = 1
    if held_keys['2']: block_pick = 2
    if held_keys['3']: block_pick = 3
    if held_keys['4']: block_pick = 4


app.run()
