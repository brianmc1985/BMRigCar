### 🚗 BM Rig Car Addon
This Blender addon, developed by Bruno Marchisio Simone, automates the creation of a car rig with separate wheels. It's designed for Blender version 4.5.0 and later, and can be found in the 3D Viewport sidebar under "BM Rig Car".

***

### ⚙️ How it works
The addon operates through two main steps:

1.  **Create Armature**: This function generates a complete armature for the car. It places a **Root** bone at the center of the car's main body and creates separate bones for steering, the car body, and each individual wheel. It also sets up bones for wheel suspension. The armature includes various constraints and drivers:
    * **Steer Bone**: A `LIMIT_LOCATION` constraint on the Steer bone restricts its movement along the X-axis. This bone controls the front wheels' steering.
    * **Wheel Direction Bones**: `TRANSFORM` constraints link the rotation of the front wheel direction bones to the Steer bone's location, allowing the wheels to turn when the Steer bone moves.
    * **Body Bone**: A `TRANSFORM` constraint on the Body bone controls its rotation, providing a realistic tilting effect as the car turns.
    * **Wheel Rotation**: A driver is added to each wheel bone's Y-axis rotation, linking it to the Root bone's location. This makes the wheels spin as the car moves.
    * **Suspension**: The suspension bones are designed to automatically adjust their height based on the location of a designated ground object using a raycast function.

2.  **Join Meshes and Parent**: This function combines the car's main body and wheel meshes into a single object and parents it to the armature. It automatically creates and assigns **vertex groups** for the car's body and each wheel, ensuring the meshes deform correctly when the bones are manipulated.

***

### 🛠️ Usage
1.  **Installation**: Install the addon in Blender via `Edit > Preferences > Add-ons > Install...`.
2.  **Object Selection**: In the addon panel, select your car's main body mesh, each of the four wheel meshes (Front Left, Front Right, Rear Left, Rear Right), and a ground object.
3.  **Settings**: Adjust the `Steer Limitations`, `Steer Rotation`, `Body Rotation`, and `Wheel Rotation Factor` to customize the rig's behavior.
4.  **Rigging**: Click the **Create Armature** button, followed by the **Join Meshes and Parent** button. This will set up the complete car rig.

***

### 📄 Code Files
-   `__init__.py`: The main file that registers the addon, its classes, and its panel.
-   `armature_ops.py`: Contains the logic for creating the bones, setting up constraints, and managing the automatic suspension system.
-   `mesh_ops.py`: Handles the process of joining the meshes and parenting them to the armature with the correct vertex groups.
-   `properties.py`: Defines the custom properties displayed in the addon panel, allowing users to select objects and adjust settings.
-   `ui_panel.py`: Creates the user interface panel in the 3D Viewport sidebar.