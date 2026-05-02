using UnityEngine;

/**
 * ShipController.cs
 * Day 3: Pilot Control Layer
 * Manages manual throttle (W/S) and steering (A/D) with marine inertia.
 */
public class ShipController : MonoBehaviour
{
    [Header("Operational Settings")]
    public float maxSpeed = 15f;
    public float accelerationRate = 2f;
    public float turnSharpness = 0.5f;
    public float dragFactor = 0.95f; 

    [Header("Live Pilot State")]
    public float currentThrottle = 0f; // 0 to 100
    public float currentSpeedKnots = 0f;
    public float currentHeading = 0f;

    void Update()
    {
        ProcessPilotInput();
        CalculateVesselPhysics();
    }

    private void ProcessPilotInput()
    {
        // W/S for Incremental Throttle
        if (Input.GetKey(KeyCode.W)) 
            currentThrottle = Mathf.Clamp(currentThrottle + (accelerationRate * Time.deltaTime * 5), 0, 100);
        else if (Input.GetKey(KeyCode.S)) 
            currentThrottle = Mathf.Clamp(currentThrottle - (accelerationRate * Time.deltaTime * 10), 0, 100);

        // A/D for Steering (Only effective if vessel is moving)
        float turnInput = 0f;
        if (Input.GetKey(KeyCode.A)) turnInput = -1f;
        if (Input.GetKey(KeyCode.D)) turnInput = 1f;

        if (currentSpeedKnots > 0.5f)
        {
            float turnAmount = turnInput * turnSharpness * (currentSpeedKnots / maxSpeed) * Time.deltaTime * 50;
            transform.Rotate(Vector3.up, turnAmount);
        }
        
        currentHeading = transform.eulerAngles.y;
    }

    private void CalculateVesselPhysics()
    {
        // Target speed derived from throttle
        float targetSpeed = (currentThrottle / 100f) * maxSpeed;
        
        // Smoothly accelerate/decelerate (Inertia)
        currentSpeedKnots = Mathf.Lerp(currentSpeedKnots, targetSpeed, Time.deltaTime * (accelerationRate / 2));
        
        // Apply world movement
        transform.Translate(Vector3.forward * currentSpeedKnots * Time.deltaTime);
    }
}
