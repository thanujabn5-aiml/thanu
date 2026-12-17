1. Aim
To develop a 2D Flappy Bird game using Unity and C# programming, implementing bird movement, obstacles, collision detection and scoring.
2. Software required
- Unity 6
- Unity Hub
- Visual Studio or another C# code editor
3. Create the project
1. Open Unity Hub.
2. Click New Project.
3. Select 2D (Built-In Render Pipeline).
4. Enter project name FlappyBird1.
5. Select the project location.
6. Click Create Project.
7. Wait for Unity Editor to open.
Phase 1: Create the game objects
Step 1: Create the bird
1. Right-click in the Hierarchy.
2. Select 2D Object → Sprites → Circle.
3. Rename it Bird.
4. Set Position X = -2, Y = 0, Z = 0.
5. Set Scale X = 0.6, Y = 0.6, Z = 1.
6. Change Sprite Renderer colour to yellow.
Step 2: Add physics to the bird
1. Select Bird.
2. Click Add Component.
3. Add Rigidbody 2D.
4. Set Gravity Scale = 1.
5. Add Circle Collider 2D.
Step 3: Create the pipe
1. Right-click Hierarchy.
2. Select 2D Object → Sprites → Square.
3. Rename it Pipe.
4. Set Scale X = 0.7, Y = 4, Z = 1.
5. Change its colour to green.
6. Add Box Collider 2D.
Step 4: Create the ground
1. Add another Square sprite.
2. Rename it Ground.
3. Set Position Y = -4.
4. Set Scale X = 12, Y = 0.5, Z = 1.
5. Change its colour to brown.
6. Add Box Collider 2D.
Phase 2: Create the C# scripts
Step 5: Create the BirdController script
1. In the Project window, right-click inside Assets.
2. Select Create → Folder.
3. Name the folder Scripts.
4. Open the Scripts folder.
5. Right-click → Create → MonoBehaviour Script (or C# Script, depending on your Unity version).
6. Name it BirdController.
7. Double-click it to open in Visual Studio.
8. Delete the existing code and paste this:
Program 1: BirdController.cs
using UnityEngine;

public class BirdController : MonoBehaviour
{
    public float jumpForce = 5f;
    Rigidbody2D rb;

    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            rb.linearVelocity = Vector2.up * jumpForce;
        }
    }
}


9. Save the script using Ctrl + S.
10. Return to Unity.
11. Drag BirdController onto the Bird object in the Hierarchy.
Expected result: When you press Spacebar, the bird jumps upwards.

Unity 6 note: This uses the classic Input Manager for keyboard input. If your project is configured for the new Input System only, change Edit → Project Settings → Player → Active Input Handling to Both, then restart Unity if prompted.
Step 6: Create the pipe pair
We need two pipes with a gap between them.
1. Create an empty GameObject in the Hierarchy.
2. Rename it PipePair.
3. Right-click PipePair → 2D Object → Sprites → Square.
4. Rename the child TopPipe.
5. Set its local Position Y = 2.5.
6. Set its Scale X = 0.7, Y = 3, Z = 1.
7. Set its colour to green.
8. Add Box Collider 2D.
Now duplicate TopPipe using Ctrl + D.
9. Rename the duplicate BottomPipe.
10. Set its local Position Y = -2.5.
11. Keep the same scale and colour.
Step 7: Add the scoring area
1. Right-click PipePair and create another Square sprite.
2. Rename it ScoreZone.
3. Set local Position to X = 0, Y = 0.
4. Set Scale X = 0.2, Y = 2, Z = 1.
5. Disable its Sprite Renderer by unticking the component checkbox.
6. Add Box Collider 2D.
7. Tick Is Trigger.
Your Hierarchy should look like this:
 PipePair

 TopPipe

 BottomPipe

 ScoreZone



11. Drag PipePair from Hierarchy into your Assets folder to create a Prefab.
12. Delete the PipePair from the scene after creating the prefab.
Step 8: Create the PipeMover script
Create a new C# script named PipeMover.

Program 2: PipeMover.cs
using UnityEngine;

public class PipeMover : MonoBehaviour
{
    public float speed = 3f;

    void Update()
    {
        transform.position +=
            Vector3.left * speed * Time.deltaTime;

        if (transform.position.x < -12)
        {
            Destroy(gameObject);
        }
    }
}


Attach this script to the PipePair prefab's root object.
Step 9: Create the PipeSpawner script
Create a new C# script named PipeSpawner.

Program 3: PipeSpawner.cs
using UnityEngine;

public class PipeSpawner : MonoBehaviour
{
    public GameObject pipePrefab;

    void Start()
    {
        InvokeRepeating("SpawnPipe", 2f, 2f);
    }

    void SpawnPipe()
    {
        float y = Random.Range(-1.5f, 1.5f);

        Instantiate(pipePrefab,
            new Vector3(8, y, 0),
            Quaternion.identity);
    }
}


1. Create an empty GameObject in the Hierarchy.
2. Rename it PipeSpawner.
3. Attach the PipeSpawner script.
4. Select PipeSpawner.
5. Drag the PipePair prefab into its Pipe Prefab field in the Inspector.
Phase 3: Collision detection and scoring
Step 10: Create the GameManager script
Create a new C# script named GameManager.

Program 4: GameManager.cs
using UnityEngine;
using TMPro;
using UnityEngine.SceneManagement;

public class GameManager : MonoBehaviour
{
    public static GameManager instance;

    public TMP_Text scoreText;
    public TMP_Text gameOverText;

    int score = 0;

    void Awake()
    {
        instance = this;
        Time.timeScale = 1;
    }

    void Start()
    {
        gameOverText.gameObject.SetActive(false);
        UpdateScore();
    }

    public void AddScore()
    {
        score++;
        UpdateScore();
    }

    void UpdateScore()
    {
        scoreText.text = "Score: " + score;
    }

    public void GameOver()
    {
        gameOverText.gameObject.SetActive(true);
        Time.timeScale = 0;
    }

    void Update()
    {
        if (Time.timeScale == 0 &&
            Input.GetKeyDown(KeyCode.R))
        {
            SceneManager.LoadScene(
                SceneManager.GetActiveScene().buildIndex);
        }
    }
}


Step 11: Create the score display
1. Right-click Hierarchy.
2. Select UI → Text - TextMeshPro.
3. If Unity asks to import TMP Essentials, click Import.
4. Rename the text object ScoreText.
5. Set its text to Score: 0.
6. Position it at the top of the Game screen.
7. Increase its font size to around 36.
Step 12: Create the Game Over display
1. Right-click Hierarchy.
2. Select UI → Text - TextMeshPro.
3. Rename it GameOverText.
4. Enter the text:
GAME OVER
Press R to Restart


5. Set its alignment to centre.
6. Make the font size around 40.
7. Disable the GameOverText object using the checkbox beside its name in the Inspector.
Step 13: Create the score script
Create a C# script named PipeScore.

Program 5: PipeScore.cs
using UnityEngine;

public class PipeScore : MonoBehaviour
{
    void OnTriggerEnter2D(Collider2D other)
    {
        if (other.CompareTag("Bird"))
        {
            GameManager.instance.AddScore();
        }
    }
}


1. Attach PipeScore to the ScoreZone child of your PipePair prefab.
2. Select Bird.
3. At the top of Inspector, select Tag → Add Tag.
4. Create a tag named Bird.
5. Return to Bird and assign the Bird tag.
Step 14: Add collision detection to the bird
Open your existing BirdController.cs and add this method before the final closing brace:
void OnCollisionEnter2D(Collision2D collision)
{
    GameManager.instance.GameOver();
}


Now the bird will trigger Game Over when it touches a pipe or the ground.
Step 15: Connect the GameManager
1. Create an empty GameObject.
2. Rename it GameManager.
3. Attach the GameManager script.
4. Drag ScoreText into its Score Text field.
5. Drag GameOverText into its Game Over Text field.
Your Hierarchy should now look approximately like this:
 Main Camera

 Bird

 Ground

 PipeSpawner

 GameManager

 Canvas

 ScoreText

 GameOverText


 EventSystem


Phase 4: Set up and execute the game
Step 16: Set the camera and background
1. Select Main Camera.
2. Set Projection to Orthographic.
3. Set Size to 5.
4. Set Background colour to light blue.
5. Make sure the bird and pipes are visible in the Game view.
Step 17: Check the game objects
Check these settings:
Object	Component
Bird	Rigidbody 2D, Circle Collider 2D, BirdController
TopPipe	Box Collider 2D
BottomPipe	Box Collider 2D
ScoreZone	Box Collider 2D (Is Trigger), PipeScore
PipePair	PipeMover
PipeSpawner	PipeSpawner
Ground	Box Collider 2D
GameManager	GameManager
Step 18: Execute the game
1. Save the scene using Ctrl + S.
2. Click the Play button at the top.
3. Press Spacebar to make the bird jump.
4. Avoid touching the pipes and ground.
5. Pass through the pipe gaps to increase the score.
6. If the bird hits an obstacle, Game Over appears.
7. Press R to restart.
