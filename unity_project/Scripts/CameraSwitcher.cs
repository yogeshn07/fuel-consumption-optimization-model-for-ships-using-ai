using UnityEngine;

/**
 * CameraSwitcher.cs
 * Transitions between a Hull View (External) and a Bridge View (Person View).
 */
public class CameraSwitcher : MonoBehaviour
{
    [Header("Camera Views")]
    [Tooltip("Place an empty Transform here for the external Hull view.")]
    public Transform hullView;
    
    [Tooltip("Place an empty Transform here for the Bridge view (internal person perspective).")]
    public Transform bridgeView;

    [Header("Settings")]
    public float transitionSpeed = 5.0f;

    private bool isBridgeViewActive = false;
    private Transform mainCameraTransform;

    void Start()
    {
        // Find the main camera in the scene
        if (Camera.main != null)
        {
            mainCameraTransform = Camera.main.transform;
            
            // Start at the hull view position instantly if assigned
            if (hullView != null)
            {
                mainCameraTransform.position = hullView.position;
                mainCameraTransform.rotation = hullView.rotation;
            }
        }
        else
        {
            Debug.LogError("No Main Camera found in the scene! Please tag your camera as 'MainCamera'.");
        }
    }

    void Update()
    {
        // Toggle view when the 'C' key is pressed
        if (Input.GetKeyDown(KeyCode.C))
        {
            isBridgeViewActive = !isBridgeViewActive;
        }
    }

    void LateUpdate()
    {
        if (mainCameraTransform == null) return;

        // Determine which target position to move towards
        Transform target = isBridgeViewActive ? bridgeView : hullView;

        if (target != null)
        {
            // Smoothly move and rotate the camera to the selected position
            mainCameraTransform.position = Vector3.Lerp(mainCameraTransform.position, target.position, Time.deltaTime * transitionSpeed);
            mainCameraTransform.rotation = Quaternion.Slerp(mainCameraTransform.rotation, target.rotation, Time.deltaTime * transitionSpeed);
        }
    }
}
