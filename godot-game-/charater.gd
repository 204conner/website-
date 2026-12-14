extends CharacterBody2D
var direction_x: float
var speed := 50 
@export var jump_strength := 75
@export var gravity := 100
func get_input():
	direction_x = Input.get_axis("left","right")
	if Input.is_action_just_pressed("jump"):
		velocity.y = -jump_strength
	if Input.is_action_just_released("jump"):
		if Input.is_action_just_pressed("jump"):
			velocity.y = -jump_strength * 2
func apply_gravity(delta):
	velocity.y += gravity * delta
func _physics_process(delta: float) -> void:
	get_input()
	velocity.x = direction_x * speed
	apply_gravity(delta)
	move_and_slide()
