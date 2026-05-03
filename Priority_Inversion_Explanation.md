# Priority Inversion in FreeRTOS

Priority Inversion is a scenario in real-time operating systems where a high-priority task is indirectly preempted by a lower-priority task, effectively inverting the assigned priorities of the tasks.

## The Scenario
Imagine three tasks with different priorities:
*   **Task H (High):** Critical task that needs to run immediately.
*   **Task M (Medium):** A standard task.
*   **Task L (Low):** A background task.

### The Problem Sequence
1.  **Task L** starts and acquires a shared resource (e.g., a UART via a Binary Semaphore).
2.  **Task H** wakes up and attempts to acquire the same resource. Since **Task L** holds it, **Task H** blocks.
3.  **Task M** wakes up. Since its priority is higher than **Task L**, it preempts **Task L** and starts running.
4.  **Task H** is now stuck waiting for **Task L**, but **Task L** cannot run because **Task M** is using the CPU.

**Result:** The High-priority task is delayed by a Medium-priority task that doesn't even use the shared resource. This is **Priority Inversion**.

---

## The Solution: Priority Inheritance (Mutexes)

In FreeRTOS, **Mutexes** are designed specifically for mutual exclusion and include a mechanism called **Priority Inheritance** to solve this problem.

### How Mutexes Solve It
1.  When **Task H** attempts to take a Mutex held by **Task L**, FreeRTOS notices the priority conflict.
2.  The kernel **temporarily raises** the priority of **Task L** to match **Task H**.
3.  Now, when **Task M** wakes up, it **cannot** preempt **Task L** because **Task L** is currently "acting" as a High-priority task.
4.  **Task L** finishes its work quickly and releases the Mutex.
5.  As soon as the Mutex is released, **Task L**'s priority drops back to its original low level.
6.  **Task H** immediately acquires the Mutex and begins execution.

## Comparison: Binary Semaphore vs. Mutex

| Feature | Binary Semaphore | Mutex |
| :--- | :--- | :--- |
| **Primary Use** | Synchronization (Events/ISRs) | Mutual Exclusion (Resources) |
| **Initial State** | Empty (0) | Available (1) |
| **Priority Inheritance** | No | Yes |
| **Ownership** | No (Any task/ISR can give) | Yes (Must be given by the taker) |

---
*Note: For protecting shared resources like UART, Sensors, or Global Buffers, a **Mutex** is almost always the safer choice to ensure system determinism.*
