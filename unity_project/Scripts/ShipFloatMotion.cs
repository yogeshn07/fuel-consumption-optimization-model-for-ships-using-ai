using UnityEngine;

/**
 * ShipFloatMotion.cs
 * Day 3: Maritime Realism Layer
 * Simulates gentle bobbing and swaying in the water environment.
 */
public class ShipFloatMotion : MonoBehaviour
{
    [Header("Buoyancy Effects")]
    public float floatAmplitude = 0.2f;
    public float floatFrequency = 1.0f;
    
    [Header("Ocean Swaying")]
    public float rollAmount = 2.0f;
    public float pitchAmount = 1.0f;
    public float swaySpeed = 0.6f;

    private float startY;

    void Start()
    {
        startY = transform.position.y;
    }

    void Update()
    {
        // Vertical Bobbing
        float newY = startY + Mathf.Sin(Time.time * floatFrequency) * floatAmplitude;
        transform.position = new Vector3(transform.position.x, newY, transform.position.z);

        // Procedural Swaying (Roll and Pitch)
        float roll = Mathf.Sin(Time.time * swaySpeed) * rollAmount;
        float pitch = Mathf.Cos(Time.time * swaySpeed * 1.25f) * pitchAmount;
        
        // Apply only to local axes while preserving Y rotation from Controller
        Vector3 rot = transform.eulerAngles;
        transform.rotation = Quaternion.Euler(pitch, rot.y, roll);
    }
}
