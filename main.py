import pygame
import os

#intializing it
pygame.init()

#clock to control FPS
clock=pygame.time.Clock()

#display setup
screen_width=800
screen_height=600

# Professional game fonts
small_font = pygame.font.SysFont('arial', 16)   # For UI elements
font = pygame.font.SysFont('arial', 24)         # For messages
large_font = pygame.font.SysFont('arial', 36)   # For titles
win_font = pygame.font.SysFont('arial', 48)     # For win screen

message_surface=None
message_timer_start=0
message_duration=1000 #1000 milliseconds

#physics variable
gravity=0.8
player_y_velocity=0
prop_y_velocity=0
jump_height = -18
is_on_ground=True

# Color of objects
PLAYER_COLOR=(200,50,50)
DOOR_COLOR_LOCKED=(150,20,20)
DOOR_COLOR_OPEN=(20,150,20)
COLOR_CONSOLE=(200,200,255)
COLOR_BUTTON=(200,200,0)
COLOR_BUTTON_PRESSED=(150,150,0)
COLOR_PROP=(160,82,45)
COLOR_FRAGMENT=(0,255,255)

# Level 2 colors - 8 fragment types
COLOR_KINETIC_FRAGMENT=(255,165,0)    # Orange
COLOR_TEMPORAL_FRAGMENT=(128,0,128)   # Purple  
COLOR_SPATIAL_FRAGMENT=(0,255,0)      # Green
COLOR_GRAVITY_FRAGMENT=(0,100,255)    # Blue
COLOR_MAGNETISM_FRAGMENT=(255,0,0)    # Red
COLOR_PHASE_FRAGMENT=(0,255,255)      # Cyan
COLOR_TIME_FRAGMENT=(255,255,0)       # Yellow
COLOR_DENSITY_FRAGMENT=(255,0,255)    # Magenta

# Environment colors
COLOR_QUANTUM_CORE=(255,255,255)      # White cores
COLOR_QUANTUM_BLOCK=(100,100,100)     # Gray
COLOR_ENERGY_WELL=(255,100,100)       # Red
COLOR_SPATIAL_BARRIER=(0,200,200)     # Cyan
COLOR_LASER=(255,0,0)                 # Red lasers
COLOR_PRESSURE_PLATE=(255,255,0)      # Yellow plates
COLOR_GRAVITY_WELL=(128,0,255)        # Purple wells

#defining player's dimension
console=pygame.Rect(340,560,120,40)
player=pygame.Rect(190,550,50,50)
prop=pygame.Rect(260,540,60,60)
door=pygame.Rect(770,500,30,100)
button=pygame.Rect(385,0,30,30)
fragment=pygame.Rect(750,350,20,10)
interaction_zone=console.inflate(20,20)

#variable
player_speed=3
has_fragment=False
pressed_e=False
is_button_pressed=False
game_won=False
console_instruction_shown=False  # Track if we've shown the console instruction

# Level system
current_level=1
level_transition=False
transition_timer=0

# Level 2 fragments and abilities - 8 different physics fragments!
has_kinetic_fragment=False
has_temporal_fragment=False
has_spatial_fragment=False
has_gravity_fragment=False
has_magnetism_fragment=False
has_phase_fragment=False
has_time_fragment=False
has_density_fragment=False

# Fragment abilities
kinetic_energy_stored=0
temporal_rewind_available=True
spatial_swap_target=None
gravity_field_active=False
magnetic_field_active=False
phase_mode_active=False
time_dilation_active=False
density_mode_active=False

# Level 2 complex systems
cores_activated=[False,False,False]
laser_barriers_active=[True,True,True,True]
platform_directions=[1,-1,1]  # Movement directions for platforms

# Level 2 objects - complex physics sandbox
quantum_cores=[]
quantum_blocks=[]
temporal_locks=[]
energy_wells=[]
spatial_barriers=[]
quantum_exit=None
movable_objects=[]

# New complex systems
gravity_fragment=None
magnetism_fragment=None
phase_fragment=None
time_fragment=None
density_fragment=None
pressure_plates=[]
laser_barriers=[]
moving_platforms=[]
gravity_wells=[]

#creating the game window
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Chrono-Shaper")

def reset_game():
    global player_y_velocity,prop_y_velocity,has_fragment,pressed_e, is_button_pressed,is_on_ground,game_won,message_surface
    global current_level,level_transition,has_kinetic_fragment,has_temporal_fragment,has_spatial_fragment
    global has_gravity_fragment,has_magnetism_fragment,has_phase_fragment,has_time_fragment,has_density_fragment
    global kinetic_energy_stored,temporal_rewind_available,gravity_field_active,magnetic_field_active
    global phase_mode_active,time_dilation_active,density_mode_active,cores_activated
    
    player.topleft=(190,550)
    prop.topleft=(260,540)
    player_y_velocity=0
    prop_y_velocity=0
    is_on_ground=True
    has_fragment=False
    pressed_e=False
    is_button_pressed=False
    game_won=False
    message_surface=None
    current_level=1
    level_transition=False
    console_instruction_shown=False
    has_kinetic_fragment=False
    has_temporal_fragment=False
    has_spatial_fragment=False
    has_gravity_fragment=False
    has_magnetism_fragment=False
    has_phase_fragment=False
    has_time_fragment=False
    has_density_fragment=False
    kinetic_energy_stored=0
    temporal_rewind_available=True
    gravity_field_active=False
    magnetic_field_active=False
    phase_mode_active=False
    time_dilation_active=False
    density_mode_active=False
    cores_activated=[False,False,False]

def setup_level_2():
    global current_level,quantum_cores,quantum_blocks,temporal_locks,energy_wells,spatial_barriers
    global player,prop,kinetic_fragment,temporal_fragment,spatial_fragment,quantum_exit,movable_objects
    global gravity_fragment,magnetism_fragment,phase_fragment,time_fragment,density_fragment
    global pressure_plates,laser_barriers,moving_platforms,gravity_wells
    
    current_level = 2
    # Player keeps antigravity fragment from level 1
    
    # Reset player position for level 2
    player.topleft = (50, 550)
    
    # COMPLEX OBJECTIVE: Activate 3 quantum cores in specific sequence while avoiding death zones
    quantum_cores = [
        pygame.Rect(150, 100, 20, 20),   # Core 1 - high up left
        pygame.Rect(650, 400, 20, 20),   # Core 2 - right side, protected
        pygame.Rect(400, 50, 20, 20),    # Core 3 - center top, hardest to reach
    ]
    quantum_exit = pygame.Rect(350, 550, 100, 50)   # Exit only opens when all cores activated
    
    # 8 DIFFERENT PHYSICS FRAGMENTS - positioned more accessibly but still challenging
    kinetic_fragment = pygame.Rect(120, 450, 15, 8)      # Orange - kinetic energy
    temporal_fragment = pygame.Rect(650, 350, 15, 8)     # Purple - time manipulation  
    spatial_fragment = pygame.Rect(300, 250, 15, 8)      # Green - teleportation
    gravity_fragment = pygame.Rect(400, 180, 15, 8)      # Blue - gravity control (more accessible)
    magnetism_fragment = pygame.Rect(200, 380, 15, 8)    # Red - magnetic fields
    phase_fragment = pygame.Rect(550, 120, 15, 8)        # Cyan - phase through matter
    time_fragment = pygame.Rect(450, 500, 15, 8)         # Yellow - time dilation
    density_fragment = pygame.Rect(150, 220, 15, 8)      # Pink - change object density
    
    # COMPLEX ENVIRONMENT with multiple interactive systems
    
    # Pressure plates that activate/deactivate barriers
    pressure_plates = [
        pygame.Rect(250, 580, 40, 20),    # Plate 1
        pygame.Rect(550, 580, 40, 20),    # Plate 2  
        pygame.Rect(180, 300, 40, 20),    # Plate 3
    ]
    
    # Laser barriers that kill player but can be disabled
    laser_barriers = [
        pygame.Rect(320, 400, 5, 200),    # Vertical laser 1
        pygame.Rect(480, 200, 5, 200),    # Vertical laser 2
        pygame.Rect(200, 250, 200, 5),    # Horizontal laser 1
        pygame.Rect(500, 350, 150, 5),    # Horizontal laser 2
    ]
    
    # Moving platforms that require timing
    moving_platforms = [
        pygame.Rect(350, 300, 80, 20),    # Platform 1
        pygame.Rect(150, 180, 60, 20),    # Platform 2
        pygame.Rect(550, 250, 70, 20),    # Platform 3
    ]
    
    # Gravity wells that pull objects toward them
    gravity_wells = [
        pygame.Rect(400, 400, 30, 30),    # Central gravity well
        pygame.Rect(650, 150, 25, 25),    # Upper right well
        pygame.Rect(100, 300, 25, 25),    # Left well
    ]
    
    # Quantum blocks that can be used as platforms and obstacles
    quantum_blocks = [
        pygame.Rect(300, 450, 120, 150),  # Huge block blocking path
        pygame.Rect(500, 50, 100, 100),   # Block protecting core 3
        pygame.Rect(150, 300, 80, 100),   # Platform block (shorter for easier access)
        pygame.Rect(350, 200, 100, 20),   # Thin platform block
        pygame.Rect(480, 180, 60, 20),    # Platform near gravity fragment
        pygame.Rect(50, 380, 60, 80),     # Block near fragment
    ]
    
    # Energy wells for kinetic absorption - limited and strategic
    energy_wells = [
        pygame.Rect(80, 580, 60, 20),     # Well 1
        pygame.Rect(680, 580, 60, 20),    # Well 2
    ]
    
    # Spatial barriers - reduced for better accessibility
    spatial_barriers = [
        pygame.Rect(250, 0, 15, 350),     # Major divider wall (shorter)
        pygame.Rect(450, 250, 15, 350),   # Central barrier (moved down)
        pygame.Rect(0, 150, 80, 15),      # Left wall extension (shorter)
        pygame.Rect(700, 0, 15, 200),     # Right wall (shorter)
        pygame.Rect(320, 150, 100, 15),   # Ceiling barrier (shorter)
    ]

running=True
while running:
    #check for every event
    for event in pygame.event.get():
        #1st defined even is clicking on the x button
        if event.type==pygame.QUIT:
            running=False

        #jump event
        if event.type==pygame.KEYDOWN:#KEYDOWN checks if key is pressed or nto
            if event.key==pygame.K_r:
                reset_game()
            if not game_won:
                if event.key==pygame.K_SPACE and is_on_ground:
                    player_y_velocity=jump_height
                    is_on_ground=False
            #console player interaction (Level 1)
                if current_level == 1 and event.key==pygame.K_e and has_fragment and player.colliderect(interaction_zone):
                    if not pressed_e:
                        print("Reality bending initiated... Code rewriting in progress...")
                        # Create a marker file to trigger the hook
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('ANTIGRAVITY_ACTIVATED')
                        pressed_e=True
                        
                # Level 2 fragment abilities - 8 DIFFERENT PHYSICS POWERS!
                if current_level == 2:
                    # 1. KINETIC ENERGY (K) - Launch objects with stored energy
                    if event.key==pygame.K_k and has_kinetic_fragment and kinetic_energy_stored > 0:
                        print("Kinetic energy released! Reality rewriting...")
                        energy_force = kinetic_energy_stored
                        
                        # Launch quantum blocks as projectiles/platforms
                        for block in quantum_blocks:
                            if abs(player.centerx - block.centerx) < 150:
                                direction = 1 if player.centerx < block.centerx else -1
                                block.x += direction * energy_force
                                block.y -= energy_force // 3  # Launch upward too
                                block.x = max(0, min(screen_width - block.width, block.x))
                                block.y = max(0, block.y)
                        
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('KINETIC_ENERGY_RELEASED')
                        kinetic_energy_stored = 0
                    
                    # 2. GRAVITY CONTROL (G) - Create gravity fields
                    if event.key==pygame.K_g and has_gravity_fragment:
                        gravity_field_active = not gravity_field_active
                        print("Gravity field toggled!")
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('GRAVITY_FIELD_ACTIVATED')
                    
                    # 3. MAGNETISM (M) - Pull/push metal objects
                    if event.key==pygame.K_m and has_magnetism_fragment:
                        magnetic_field_active = not magnetic_field_active
                        print("Magnetic field toggled!")
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('MAGNETISM_ACTIVATED')
                    
                    # 4. PHASE (P) - Walk through walls
                    if event.key==pygame.K_p and has_phase_fragment:
                        phase_mode_active = not phase_mode_active
                        print("Phase mode toggled!")
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('PHASE_MODE_ACTIVATED')
                    
                    # 5. TIME DILATION (Q) - Slow down time
                    if event.key==pygame.K_q and has_time_fragment:
                        time_dilation_active = not time_dilation_active
                        print("Time dilation toggled!")
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('TIME_DILATION_ACTIVATED')
                    
                    # 6. DENSITY CONTROL (D) - Make objects lighter/heavier
                    if event.key==pygame.K_d and has_density_fragment:
                        density_mode_active = not density_mode_active
                        print("Density control toggled!")
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('DENSITY_CONTROL_ACTIVATED')
                    
                    # 7. SPATIAL TELEPORT (S) - Teleport to any visible location
                    if event.key==pygame.K_s and has_spatial_fragment:
                        print("Spatial teleport! Reality shifting...")
                        # Teleport to a strategic location (can be enhanced by hook)
                        mouse_pos = pygame.mouse.get_pos()
                        player.centerx = mouse_pos[0]
                        player.centery = mouse_pos[1]
                        # Keep player on screen
                        player.x = max(0, min(screen_width - player.width, player.x))
                        player.y = max(0, min(screen_height - player.height, player.y))
                        
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('SPATIAL_TELEPORT_ACTIVATED')
                    
                    # 8. TEMPORAL REWIND (T) - Reset environment state
                    if event.key==pygame.K_t and has_temporal_fragment and temporal_rewind_available:
                        print("Time rewind activated! Reality bending...")
                        # Reset player and some objects to previous state
                        player.topleft = (50, 550)
                        player_y_velocity = 0
                        # Reset some quantum blocks to original positions (partial rewind)
                        if len(quantum_blocks) > 0:
                            quantum_blocks[0] = pygame.Rect(300, 450, 120, 150)
                        temporal_rewind_available = False
                        
                        os.makedirs('.kiro', exist_ok=True)
                        with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                            f.write('TEMPORAL_REWIND_ACTIVATED')
                            
                    # Antigravity (carried from level 1)
                    if event.key==pygame.K_e and has_fragment:
                        if not pressed_e:
                            print("Antigravity field activated!")
                            os.makedirs('.kiro', exist_ok=True)
                            with open('.kiro/reality_bend_trigger.txt', 'w') as f:
                                f.write('ANTIGRAVITY_ACTIVATED')
                            pressed_e = not pressed_e


    if not game_won:               
    #for movement of player
        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -=player_speed
        if keys[pygame.K_RIGHT]:
            player.x +=player_speed
     
        #player with fragment (Level 1)
        if current_level == 1 and not has_fragment and player.colliderect(fragment):
            has_fragment=True
            message_surface=font.render("Antigravity Fragment acquired",True,(0,255,255))
            message_timer_start=pygame.time.get_ticks()
            
        # Show console instruction when player first touches console after getting fragment
        if current_level == 1 and has_fragment and not console_instruction_shown and player.colliderect(interaction_zone):
            console_instruction_shown=True
            message_surface=font.render("Press E to activate antigravity!",True,(255,255,0))
            message_timer_start=pygame.time.get_ticks()
            
        # Level 2 fragment collection - 8 different physics fragments
        if current_level == 2:
            if not has_kinetic_fragment and player.colliderect(kinetic_fragment):
                has_kinetic_fragment=True
                message_surface=font.render("Kinetic Fragment acquired",True,(255,165,0))
                message_timer_start=pygame.time.get_ticks()
                
            if not has_temporal_fragment and player.colliderect(temporal_fragment):
                has_temporal_fragment=True
                message_surface=font.render("Temporal Fragment acquired",True,(128,0,128))
                message_timer_start=pygame.time.get_ticks()
                
            if not has_spatial_fragment and player.colliderect(spatial_fragment):
                has_spatial_fragment=True
                message_surface=font.render("Spatial Fragment acquired",True,(0,255,0))
                message_timer_start=pygame.time.get_ticks()
                
            if not has_gravity_fragment and player.colliderect(gravity_fragment):
                has_gravity_fragment=True
                message_surface=font.render("Gravity Fragment acquired",True,(0,100,255))
                message_timer_start=pygame.time.get_ticks()
                
            if not has_magnetism_fragment and player.colliderect(magnetism_fragment):
                has_magnetism_fragment=True
                message_surface=font.render("Magnetism Fragment acquired",True,(255,0,0))
                message_timer_start=pygame.time.get_ticks()
                
            if not has_phase_fragment and player.colliderect(phase_fragment):
                has_phase_fragment=True
                message_surface=font.render("Phase Fragment acquired",True,(0,255,255))
                message_timer_start=pygame.time.get_ticks()
                
            if not has_time_fragment and player.colliderect(time_fragment):
                has_time_fragment=True
                message_surface=font.render("Time Fragment acquired",True,(255,255,0))
                message_timer_start=pygame.time.get_ticks()
                
            if not has_density_fragment and player.colliderect(density_fragment):
                has_density_fragment=True
                message_surface=font.render("Density Fragment acquired",True,(255,0,255))
                message_timer_start=pygame.time.get_ticks()

       # for horizontal collison
       #player with door (Level 1 only)
        if current_level == 1:
            if not is_button_pressed and player.colliderect(door):
                if keys[pygame.K_RIGHT]:
                    player.right=door.left
            #player with console
            if player.colliderect(console):
                if keys[pygame.K_RIGHT]:
                    player.right=console.left
                elif keys[pygame.K_LEFT]:
                    player.left=console.right
                    
        # Level 2 collision system with PHASE MODE
        elif current_level == 2:
            # PHASE MODE - can walk through barriers but not other objects
            if not phase_mode_active:
                # Normal collision with quantum blocks
                for block in quantum_blocks:
                    if player.colliderect(block):
                        if keys[pygame.K_RIGHT]:
                            player.right = block.left
                        elif keys[pygame.K_LEFT]:
                            player.left = block.right
                            
                # Collision with spatial barriers (unless phasing)
                for barrier in spatial_barriers:
                    if player.colliderect(barrier):
                        if keys[pygame.K_RIGHT]:
                            player.right = barrier.left
                        elif keys[pygame.K_LEFT]:
                            player.left = barrier.right
            
            # Pressure plate activation
            for i, plate in enumerate(pressure_plates):
                if player.colliderect(plate):
                    # Toggle laser barriers when stepping on plates
                    if i < len(laser_barriers_active):
                        laser_barriers_active[i] = not laser_barriers_active[i]
        
        #player with prop
        if current_level == 1 and player.colliderect(prop):
            if keys[pygame.K_RIGHT]:
                prop.x+=player_speed
                #prop with console
                if prop.colliderect(console):
                   prop.right=console.left
                   player.right=prop.left

            elif keys[pygame.K_LEFT]:
                prop.x-=player_speed
                if prop.left<0:
                    prop.left=0
                    player.left=prop.right
    
        #setting boundaries
        #variable_name.left is an attribute given by pygame that tells the left hand xcoordiinate 
        #of the variable
        #for player
        if player.left<0:
            player.left=0
        if player.right>screen_width:
            player.right=screen_width
    
      #for prop
        if current_level == 1:
            if prop.right>screen_width:
               prop.right=screen_width
    
        # PHYSICS SYSTEM - REALITY BENDING ZONE START
        if current_level == 1:
            if not pressed_e:
                # Normal gravity physics
                player_y_velocity += gravity
                player.y += player_y_velocity
            else:
                # ANTIGRAVITY ACTIVATED - Reality has been rewritten!
                antigravity = -0.2
                player_y_velocity += antigravity
                prop_y_velocity += antigravity
                if keys[pygame.K_UP]:
                    player_y_velocity -= 0.4
                if keys[pygame.K_DOWN]:
                    player_y_velocity += 0.4
            
                player.y += player_y_velocity
                prop.y += prop_y_velocity
                
        elif current_level == 2:
            # LEVEL 2 COMPLEX MULTI-FRAGMENT PHYSICS SYSTEM
            base_gravity = gravity
            time_factor = 0.5 if time_dilation_active else 1.0  # Time dilation effect
            
            # 1. ANTIGRAVITY FIELD (from level 1)
            if pressed_e and has_fragment:
                base_gravity = -0.4 * time_factor
                if keys[pygame.K_UP]:
                    player_y_velocity -= 0.6 * time_factor
                if keys[pygame.K_DOWN]:
                    player_y_velocity += 0.6 * time_factor
                
                # Antigravity affects quantum blocks
                for block in quantum_blocks:
                    if abs(player.centerx - block.centerx) < 120:
                        block.y -= 1 * time_factor  # Blocks float up
                        block.y = max(0, block.y)
            
            # 2. GRAVITY FIELD CONTROL
            if gravity_field_active and has_gravity_fragment:
                # Create localized gravity wells around player
                for block in quantum_blocks:
                    if abs(player.centerx - block.centerx) < 100:
                        # Pull blocks toward player
                        if block.centerx < player.centerx:
                            block.x += 2 * time_factor
                        else:
                            block.x -= 2 * time_factor
            
            # 3. MAGNETIC FIELD EFFECTS
            if magnetic_field_active and has_magnetism_fragment:
                # Magnetic field pulls/pushes metal objects
                for block in quantum_blocks:
                    if abs(player.centerx - block.centerx) < 150:
                        # Alternate between attraction and repulsion
                        direction = 1 if (block.x // 50) % 2 == 0 else -1
                        block.x += direction * 1.5 * time_factor
                        block.x = max(0, min(screen_width - block.width, block.x))
            
            # 4. DENSITY CONTROL EFFECTS
            if density_mode_active and has_density_fragment:
                # Make objects lighter (float more) or heavier (sink faster)
                density_factor = 0.3  # Lighter objects
                base_gravity *= density_factor
                for block in quantum_blocks:
                    if abs(player.centerx - block.centerx) < 100:
                        block.y -= 0.8 * time_factor  # Light objects float
                        block.y = max(0, block.y)
            
            # KINETIC ENERGY ZONE START
            # Absorb kinetic energy from impacts
            if has_kinetic_fragment and abs(player_y_velocity) > 8:
                for well in energy_wells:
                    if player.colliderect(well):
                        kinetic_energy_stored = min(100, kinetic_energy_stored + int(abs(player_y_velocity)))
                        player_y_velocity *= 0.1  # Absorb the impact
            # KINETIC ENERGY ZONE END
            
            # TEMPORAL PHYSICS ZONE START  
            # Time effects could slow down or speed up physics
            if has_temporal_fragment:
                # Temporal fragment could affect time flow
                pass
            # TEMPORAL PHYSICS ZONE END
            
            # SPATIAL PHYSICS ZONE START
            # Spatial effects for teleportation/swapping
            if has_spatial_fragment:
                # Reality bending through space manipulation
                pass
            # SPATIAL PHYSICS ZONE END
            
            player_y_velocity += base_gravity * time_factor
            player.y += player_y_velocity * time_factor
        # PHYSICS SYSTEM - REALITY BENDING ZONE END

        is_on_ground=False
        
        if current_level == 1:
            #player with door
            if player.colliderect(door):
                if player_y_velocity>0:
                    player.bottom=door.top
                    is_on_ground=True
                    player_y_velocity=0
                elif player_y_velocity<0:
                    player.top=door.bottom
                    player_y_velocity=0
        
            #player with console
            if player.colliderect(console):
                if player_y_velocity>0:
                    player.bottom=console.top
                    is_on_ground=True
                    player_y_velocity=0
                    
        elif current_level == 2:
            # Vertical collision with quantum blocks
            for block in quantum_blocks:
                if player.colliderect(block):
                    if player_y_velocity > 0:
                        player.bottom = block.top
                        is_on_ground = True
                        player_y_velocity = 0
                    elif player_y_velocity < 0:
                        player.top = block.bottom
                        player_y_velocity = 0
                        
            # Vertical collision with spatial barriers
            for barrier in spatial_barriers:
                if player.colliderect(barrier):
                    if player_y_velocity > 0:
                        player.bottom = barrier.top
                        is_on_ground = True
                        player_y_velocity = 0
                    elif player_y_velocity < 0:
                        player.top = barrier.bottom
                        player_y_velocity = 0
         #player with prop (Level 1 only)
        if current_level == 1:
            if not pressed_e:
                if player.colliderect(prop):
                    if player_y_velocity>0:
                        player.bottom=prop.top
                        is_on_ground=True
                        player_y_velocity=0
            else:
                if player.colliderect(prop):
                    if player_y_velocity<0:
                        prop.y-=0.4
                        if prop.top==0:
                            player.top=prop.bottom
                            player_y_velocity=0
                    elif player_y_velocity>0:
                        prop.y+=0.4
        
        #collison of player with bottom
        if player.bottom>screen_height:
            player.bottom=screen_height
            player_y_velocity=0
            is_on_ground=True
        #collison of player with top
        if player.top<0:
            player.top=0
            player_y_velocity=0
        #collison of prop with top (Level 1 only)
        if current_level == 1 and prop.top<0:
            prop.top=0
            prop_y_velocity=0
        #--------------------------------------------------------
        #button and prop logic to push the button (Level 1 only)
        if current_level == 1:
            if prop.colliderect(button):
                is_button_pressed=True
                prop.top=button.bottom-20
                prop_y_velocity=0
            else:
                is_button_pressed=False

        if current_level == 1 and is_button_pressed and player.colliderect(door):
            if player.right > door.left:
                level_transition = True
                transition_timer = pygame.time.get_ticks()
                setup_level_2()
                
        # Level 2 complex win condition - activate all 3 quantum cores then reach exit
        if current_level == 2:
            # Check if player touches any quantum core to activate it
            for i, core in enumerate(quantum_cores):
                if player.colliderect(core) and not cores_activated[i]:
                    cores_activated[i] = True
                    message_surface = font.render(f"Quantum Core {i+1} Activated!", True, (0,255,0))
                    message_timer_start = pygame.time.get_ticks()
            
            # Check if all cores are activated and player reaches exit
            if all(cores_activated) and player.colliderect(quantum_exit):
                game_won = True
            elif player.colliderect(quantum_exit) and not all(cores_activated):
                # Push player away if not all cores activated
                player.y = quantum_exit.top - player.height - 5
                message_surface = font.render("Activate ALL quantum cores first!", True, (255,100,100))
                message_timer_start = pygame.time.get_ticks()
                
            # Death condition - touching active lasers
            for i, laser in enumerate(laser_barriers):
                if i < len(laser_barriers_active) and laser_barriers_active[i] and player.colliderect(laser):
                    # Reset player position
                    player.topleft = (50, 550)
                    player_y_velocity = 0
                    message_surface = font.render("LASER DEATH! Respawned.", True, (255,0,0))
                    message_timer_start = pygame.time.get_ticks()

    #drawing
    screen.fill((0,0,0))
    if game_won:
        win_message_surface=win_font.render("You Win!",True,(255,255,255))
        win_message_rect=win_message_surface.get_rect(center=(screen_width//2,screen_height//2))
        screen.blit(win_message_surface,win_message_rect)
    elif level_transition:
        current_time = pygame.time.get_ticks()
        if current_time - transition_timer < 4000:  # Show for 4 seconds
            # Clean transition screen
            transition_surface=large_font.render("Level 2: Reality Sandbox",True,(255,255,255))
            transition_rect=transition_surface.get_rect(center=(screen_width//2,screen_height//2-60))
            screen.blit(transition_surface,transition_rect)
            
            objective_surface=font.render("Activate 3 quantum cores, then reach exit",True,(255,255,0))
            objective_rect=objective_surface.get_rect(center=(screen_width//2,screen_height//2-20))
            screen.blit(objective_surface,objective_rect)
            
            controls1=small_font.render("E=Antigrav  K=Kinetic  G=Gravity  M=Magnet",True,(200,200,200))
            controls1_rect=controls1.get_rect(center=(screen_width//2,screen_height//2+20))
            screen.blit(controls1,controls1_rect)
            
            controls2=small_font.render("P=Phase  Q=Time  D=Density  S=Teleport  T=Rewind",True,(200,200,200))
            controls2_rect=controls2.get_rect(center=(screen_width//2,screen_height//2+40))
            screen.blit(controls2,controls2_rect)
            
            hint_surface=small_font.render("Combine fragments creatively - infinite solutions!",True,(100,255,100))
            hint_rect=hint_surface.get_rect(center=(screen_width//2,screen_height//2+70))
            screen.blit(hint_surface,hint_rect)
        else:
            level_transition = False
    else:
        pygame.draw.rect(screen,PLAYER_COLOR,player)
        
        if current_level == 1:
            # Level 1 objects
            pygame.draw.rect(screen,COLOR_CONSOLE,console)
            pygame.draw.rect(screen,COLOR_PROP,prop)
            door_color=DOOR_COLOR_OPEN if is_button_pressed else DOOR_COLOR_LOCKED
            pygame.draw.rect(screen,door_color,door)
            if is_button_pressed:
                pressed_button=pygame.Rect(button.x,button.y,button.width,button.height-20)
                pygame.draw.rect(screen,COLOR_BUTTON_PRESSED,pressed_button)
            else:
                pygame.draw.rect(screen,COLOR_BUTTON,button)
            if not has_fragment:
                pygame.draw.rect(screen,COLOR_FRAGMENT,fragment)
                
        elif current_level == 2:
            # Draw quantum exit (only accessible when all cores activated)
            exit_color = (0,255,0) if all(cores_activated) else (100,100,100)
            pygame.draw.rect(screen, exit_color, quantum_exit)
            exit_text = font.render("EXIT", True, (0,0,0))
            screen.blit(exit_text, (quantum_exit.x + 30, quantum_exit.y + 15))
            
            # Draw 3 quantum cores with activation status
            for i, core in enumerate(quantum_cores):
                core_color = (0,255,0) if cores_activated[i] else COLOR_QUANTUM_CORE
                pygame.draw.rect(screen, core_color, core)
                core_text = font.render(f"{i+1}", True, (0,0,0))
                screen.blit(core_text, (core.x + 5, core.y + 2))
            
            # Draw quantum blocks
            for block in quantum_blocks:
                pygame.draw.rect(screen, COLOR_QUANTUM_BLOCK, block)
                
            # Draw energy wells
            for well in energy_wells:
                pygame.draw.rect(screen, COLOR_ENERGY_WELL, well)
                
            # Draw spatial barriers (different color if phasing)
            barrier_color = (100,100,100) if phase_mode_active else COLOR_SPATIAL_BARRIER
            for barrier in spatial_barriers:
                pygame.draw.rect(screen, barrier_color, barrier)
            
            # Draw laser barriers (only if active)
            for i, laser in enumerate(laser_barriers):
                if i < len(laser_barriers_active) and laser_barriers_active[i]:
                    pygame.draw.rect(screen, COLOR_LASER, laser)
            
            # Draw pressure plates
            for plate in pressure_plates:
                pygame.draw.rect(screen, COLOR_PRESSURE_PLATE, plate)
            
            # Draw gravity wells
            for well in gravity_wells:
                pygame.draw.rect(screen, COLOR_GRAVITY_WELL, well)
            
            # Draw ALL 8 fragments
            if not has_kinetic_fragment:
                pygame.draw.rect(screen, COLOR_KINETIC_FRAGMENT, kinetic_fragment)
            if not has_temporal_fragment:
                pygame.draw.rect(screen, COLOR_TEMPORAL_FRAGMENT, temporal_fragment)
            if not has_spatial_fragment:
                pygame.draw.rect(screen, COLOR_SPATIAL_FRAGMENT, spatial_fragment)
            if not has_gravity_fragment:
                pygame.draw.rect(screen, COLOR_GRAVITY_FRAGMENT, gravity_fragment)
            if not has_magnetism_fragment:
                pygame.draw.rect(screen, COLOR_MAGNETISM_FRAGMENT, magnetism_fragment)
            if not has_phase_fragment:
                pygame.draw.rect(screen, COLOR_PHASE_FRAGMENT, phase_fragment)
            if not has_time_fragment:
                pygame.draw.rect(screen, COLOR_TIME_FRAGMENT, time_fragment)
            if not has_density_fragment:
                pygame.draw.rect(screen, COLOR_DENSITY_FRAGMENT, density_fragment)
                
            # Clean objective display in top-right corner
            cores_text = f"Cores: {sum(cores_activated)}/3"
            objective_text = small_font.render(f"Objective: Activate all cores → Exit", True, (255,255,255))
            cores_status = small_font.render(cores_text, True, (0,255,0) if all(cores_activated) else (255,255,0))
            screen.blit(objective_text, (screen_width - 250, 10))
            screen.blit(cores_status, (screen_width - 80, 10))
            
            # Clean status panel in top-left
            status_y = 10
            
            # Fragment collection counter
            fragments_collected = sum([has_fragment, has_kinetic_fragment, has_temporal_fragment, 
                                     has_spatial_fragment, has_gravity_fragment, has_magnetism_fragment,
                                     has_phase_fragment, has_time_fragment, has_density_fragment])
            fragment_text = small_font.render(f"Fragments: {fragments_collected}/9", True, (255,255,255))
            screen.blit(fragment_text, (10, status_y))
            status_y += 20
            
            # Kinetic energy indicator
            if kinetic_energy_stored > 0:
                energy_text = small_font.render(f"Energy: {kinetic_energy_stored}", True, (255,165,0))
                screen.blit(energy_text, (10, status_y))
                status_y += 20
            
            # Active effects - compact indicators
            active_effects = []
            if pressed_e and has_fragment: active_effects.append("AG")
            if gravity_field_active: active_effects.append("GR")
            if magnetic_field_active: active_effects.append("MG")
            if phase_mode_active: active_effects.append("PH")
            if time_dilation_active: active_effects.append("TD")
            if density_mode_active: active_effects.append("DN")
            
            if active_effects:
                effects_text = small_font.render(f"Active: {' '.join(active_effects)}", True, (0,255,0))
                screen.blit(effects_text, (10, status_y))

        # Clean message display at bottom center
        if message_surface:
            current_time=pygame.time.get_ticks()
            if current_time-message_timer_start < message_duration:
                # Create a semi-transparent background for the message
                message_bg = pygame.Surface((message_surface.get_width() + 20, message_surface.get_height() + 10))
                message_bg.set_alpha(180)
                message_bg.fill((0,0,0))
                bg_rect = message_bg.get_rect(center=(screen_width//2, screen_height - 60))
                screen.blit(message_bg, bg_rect)
                
                message_rect=message_surface.get_rect(center=(screen_width//2, screen_height - 60))
                screen.blit(message_surface,message_rect)
            else:
                message_surface=None
    pygame.display.flip()  

    clock.tick(60)


#quit the game 
pygame.quit()