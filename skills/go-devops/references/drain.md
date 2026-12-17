# Drain sequence for a Go service

1. Establish signal handling before serving. Observe listener errors as well as termination. Use signal.NotifyContext where supported and call its stop function when appropriate to restore signal handling.
2. Mark the instance unready and stop pulling new jobs. Account for endpoint propagation and any preStop hook inside the total termination budget. Avoid canceling every active request immediately if the contract permits graceful completion.
3. Call http.Server.Shutdown using a new bounded context independent of the canceled signal. Wait for Shutdown itself even if Serve returns http.ErrServerClosed first. Track hijacked connections and WebSockets separately.
4. Allow workers needed by admitted requests to complete before closing their queues. Signal remaining workers, join and handle timeouts explicitly. Keep database and telemetry clients available until their users finish.
5. On exhaustion apply the documented policy, such as Server.Close for active HTTP connections and durable redelivery for unfinished jobs. Flush telemetry within remaining time and return an appropriate exit code.

For a 30 second grace period, an example allocation is 4 seconds for hooks and propagation, 18 for drain, 5 for cleanup and 3 for margin. Use one absolute deadline to prevent cumulative waits exceeding the budget. Measure the real platform behavior.

[HTTP shutdown](https://pkg.go.dev/net/http#Server.Shutdown) · [Pod lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/)
