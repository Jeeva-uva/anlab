Advanced Networking 2026
Lab Assignment
Lab #1: TCP Congestion Control ∗
V1.4
Authors: Roy Vermeulen, Zhiheng Yang, Jos´e Zerna
Email: z.yang@uva.nl j.e.zernatorres@uva.nl
Lab date: February 3, 2026
Submission deadline: February 13, 2026 11:59PM CET
University of Amsterdam
∗Based on an earlier document by Roy Vermeulen. Version February 3, 2026.
MNS Group, UvA
Abstract
The goal of this assignment is to develop a solid understanding of TCP congestion control through
both simulation and emulation, by exploring how TCP regulates its sending rate in response to
network conditions.
In the first part, you will use the ns-3 simulator to study TCP congestion control in a controlled,
reproducible environment with access to internal protocol state. In the second part, you will use the
Linux-based emulation tools to observe the behavior of real TCP implementations under realistic
network conditions.
You will work in pairs. Choose a colleague to work with and register your pair in the Advanced
Networking module on Canvas.
Related documents
The lecture material provides the necessary theoretical foundation for this assignment. However,
we expect you to independently explore technical documentation to fill any remaining knowledge
gaps. The following resources are provided as starting point:
• ns-3 manual: http://www.nsnam.org/doxygen/index.htmli
• ns-3 tutorial: http://www.nsnam.org/docs/release/3.27/tutorial/ns-3-tutorial.pdf
• Plotly library: https://github.com/plotly/plotly.py
• General online resources and RFCs
Submission
For Lab 1, you must submit the following three items via Canvas:
1. A single report in PDF format. The report must contain all answers, clearly motivated
and supported by correctly labeled figures and plots. Complete answers are required:
You are expected to relate your observations to the theory covered in the lectures (e.g., the
TCP state machine), the generated figures, your experimental observations, and a reasoned
explanation of any unexpected behavior or mismatches.
lab1-report-\${groupnumber}.pdf
2. An archive file (.tar.gz or .zip) containing all supporting material, including source code,
simulation and emulation outputs, and generated plots.:
lab1-data-{groupnumber}.tar.gz
Any other kind of submission will not be taken into account.
Lab 1: TCP Congestion Control page 1 of 10
MNS Group, UvA
Passing criteria
This lab is graded as Pass/Fail. To pass, your total score must be at least 24 out of 48 points
(i.e., more than half of the available points), based on the required questions in Task 1 and Task 2
(bonus tasks are not counted).
Task 1: TCP congestion simulation (22pt)
Task 1 focuses on network simulation. You will use the ns-3 simulator to study TCP data transfers
under different network conditions and congestion control configurations. The goal is to observe
and explain the dynamics of TCP congestion control in a controlled and reproducible environment,
with direct access to internal protocol variables.
Requirements for your submission of Task 1
• Plotting tools. Use Plotly to generate your plots. Plotly provides interactive features such as
zooming and panning, which are particularly useful for exploring congestion control dynamics
at different time scales. For the report submission, include static figures (e.g., exported as
PNG) generated from your Plotly visualizations.
• Report format. Use the supplied LATEX template to write a concise and well-structured
report.
• Data and figures. Provide plots and raw data logs.
• File naming convention. All files related to Task 1 must follow the naming convention
below (use lowercase file names):
lab1-group{groupnumber}-task1-question{questionnumber}.[png,jpg,log]
Examples:
lab1-group6-task1-question1.1.log
lab1-group6-task1-question1.1-xrange-0-5.png
lab1-group6-task1-experimentA-question1.1.png
Preparation
It is recommended to use the OS3 Linux server or your native Linux machine. If you choose a
different OS or use a virtual machine, the process may vary, potentially leading to various compli-
cations.
Hint: Virtualbox will not run if your XEN hypervisor is enabled. You either have to disable the
XEN hypervisor via grub or re-load the kernel module (see grub-reboot). If you have UEFI enabled,
you will have to enroll the key of Virtualbox in the MOK Manager(secure boot only).
Lab 1: TCP Congestion Control page 2 of 10
MNS Group, UvA
Install the Vagrant environment and load the VirtualBox kernel modules:
sudo apt install vagrant virtualbox wget
sudo modprobe vboxdrv vboxnetadp vboxnetflt vboxpci
Vagrant environment setup. Download and set up the Vagrant environment and the AN lab
files. The provided Vagrant boxes are based on Ubuntu 16.04. You can obtain root privileges using
sudo and install additional packages if needed.
wget http://software.os3.nl/AdvancedNetworking/an2026-lab1.tar.gz
Extract the ns327.box file and run the following commands:
vagrant box add ns327.box --name ns327
cd an-lab1/task1
vagrant up
vagrant ssh
Testing the ns-3 installation. To verify that the simulator is correctly installed, navigate to
the ns3 directory inside the Vagrant box and run a simple test program:
cd ns-allinone-3.27/ns-3.27/
./waf --run hello-simulator
If the test completes successfully, you are ready to proceed with Task 1.
TCP simulation example. Read carefully the code available in examples/tcp/tcp-variants-comparison.cc
and familiarize yourself with the available options.
You can run this example using:
./waf --run tcp-variants-comparison --command-template="%s --tracing=1 --pcap_tracing=1 \
--duration=100"
Note that by setting the tracing and pcap tracing options to 1 (true) you will generate several
output files in the working directory inside the Vagrant VM. Make sure to copy this data to your
machine for further analysis.
Scenario 1: TcpNewReno
In this scenario you will investigate the behavior of the TCP New Reno congestion control algorithm.
To select the TCP New Reno implementation, explicitly specify it as a command line option:
./waf --run tcp-variants-comparison --command-template="%s --tracing=1 --pcap_tracing=1 \
--duration=300 --sack=true --prefix_name=TcpNewReno --transport_prot=TcpNewReno"
Lab 1: TCP Congestion Control page 3 of 10
MNS Group, UvA
Event Time (s) Current CWND (bytes) Next CWND(bytes) FlightSize SSTH New State
...
...
...
Table 1: TCP congestion control state transitions observed in Scenario 1 (TCP NewReno)
Hint: Inside the Vagrant virtual machine, there are /vagrant directories that are linked to the
project directory on the host machine (e.g., an-lab1/task1 or an-lab1/task2. That will help you
share data between the virtual machine and the host system.
Hint: Use Plotly’s interactive features (e.g., zooming and panning) to explore the data at different
time scales. Identify time intervals where congestion events or state transitions occur, and export
representative views for inclusion in your report.
• Q1.1 Plot the slow-start threshold (SSTH) as a function of time from 0.0 s to 300.0 s. Then,
create a second plot zoomed into an interval where a congestion event or state transition
occurs (clearly indicate the chosen time interval). Discuss the observed behavior.(2 pts)
• Q1.2 Plot the amount of data in flight (INFLIGHT) as a function of time from 0.0 s to 300.0 s.
Discuss the observed behavior. (2 pts)
• Q1.3 Plot the congestion window (cwnd as a function of time from 0.0 s to 300.0 s. Discuss
the observed growth and reduction patterns. (2 pts)
• Q1.4 Identify the points in time at which TCP transitions between slow start, congestion
avoidance, and fast retransmit/fast recovery. Using these transition points, fill in Table 1.
For each event, specify the time, the congestion window before and after the change, the
slow-start threshold, the resulting TCP state, and the event that triggered the transition.
Include the initial TCP state. (1 pts)
Scenario 2: TCP performance
The aim of this section is to study the impact of different network and protocol parameters on TCP
performance.
Experiment A: TCP without SACK
Replicate scenario 1 of the simulation with Selective Acknowledgment (SACK) disabled: Sack=false.
• Q1.5 Answer questions Q1.1–Q1.3 again for this configuration. Compare the resulting plots
with those obtained in Scenario 1 and discuss the observed differences.(5 pts)
Lab 1: TCP Congestion Control page 4 of 10
MNS Group, UvA
Experiment B: TCP without SACK and with Packet Loss
Replicate Scenario 1 with SACK disabled and a packet loss probability of 3%: error p=0.03,
Sack=false, and transfer duration of 300 s.
• Q1.6 Answer questions Q1.1–Q1.3 again for this configuration. Compare the results with
those from Scenario 1 and Experiment A, and discuss the impact of packet loss on TCP
behavior. (5 pts)
Experiment C: Increased Round-Trip Time
Replicate Scenario 1 with an increased delay of 250 ms:delay=250ms, Sack=true and transfer
duration of 300 s.
• Q1.7 Answer Questions Q1.1–Q1.3 again for this configuration. Compare the results with
those from Scenario 1 and discuss how increased RTT affects TCP congestion control. (5 pts)
Task 2: Emulation of TCP Congestion Window (26 pts)
Task 2 focuses on network emulation. In this task, you will use netem and the traffic control
(tc) facilities on the Linux host to emulate different network conditions, change congestion control
algorithms and analyze the resulting congestion window dynamics.
Requirements for your submission of Task 2
• Plotting. Use Plotly to generate your plots. Students are expected to parse the provided log
files (e.g., using Python) to extract the relevant fields for visualization. Plotly’s interactive
features are useful for exploring congestion window dynamics at different time scales. For the
report submission, include static figures (e.g., exported as PNG).
• Report format. Use the supplied LATEX template to write a concise and well-structured
report.
• File naming convention. All files related to Task 2 must follow the naming convention
below (use lowercase file names):
lab1-group${groupnumber}-task2-question${questionnumber}.[png,jpg,log]
Examples:
lab1-group6-task2-question1.1.log
lab1-group6-task2-question1.1-xrange-0-5.png
Lab 1: TCP Congestion Control page 5 of 10
MNS Group, UvA
Preparation
Start the Vagrant environment for Task 2:
cd an-lab1/task2
vagrant up
Verify basic connectivity and traffic generation by opening two terminals in the an-lab1/task2
directory.
Start the iperf server. In the first terminal, connect to the sink virtual machine and start the
iperf server.
vagrant ssh sink
iperf -s
Start the iperf client. In the second terminal, connect to the source virtual machine and start
the iperf client.
vagrant ssh source
iperf -c sink
If traffic is successfully generated, the environment is ready for the experiments below.
Tools Overview
The following tools are used throughout Task 2. Make sure you understand their purpose and
correct usage before starting the experiments.
1. TCP probe: In our experiments you can used tcp probe along with iperf to record the state
of TCP connection in response to incoming packet. You can read the output of tcp probe
from /proc/net/tcpprobe using dd if=/proc/net/tcpprobe ibs=128 obs=128. The last
output line may be truncated; remove this before plotting.
Tcp probe can be loaded as a kernel module:
modprobe tcp_probe port=5001 full=1
The module generates the most interesting data at the sender side. In order to make the lab
not affected by other factors, please remove the tcp probe module every time before starting
a new emulation using modprobe -r tcp probe and then add it again.
2. IPerf(2): Iperf is tool which you can use to generate the network traffic. The advantage of
using iperf is that it allows us to tune various network parameters. Iperf reports bandwidth
jitter and loss (In case of TCP transmission). Iperf has to be run at server and client side,
Lab 1: TCP Congestion Control page 6 of 10
MNS Group, UvA
also iperf has its own TCP version ( it is not dependent on TCP version of the underlying
system). This can be selected by -Z flag ( e.g. Iperf -c -Z cubic).
To make sure that the system you use is in sync with the experimental set up, you must
select the same TCP congestion algorithm at system level as used with iperf. You can
use the command ”cat /proc/sys/net/ipv4/tcp available congestion control” to know how
many congestion algorithm the machine can support. Use the command (echo ”cubic” >
/proc/sys/net/ipv4/tcp congestion control) to change the congestion algorithm for the entire
machine.
3. netem: netem is a command line network emulator for testing network protocols. You can
use this emulator in combination with traffic control (tc) tool to set network parameters like
delay and loss by choosing the appropriate interface device.
Example command:
tc qdisc add dev eth1337 root netem delay 100ms loss 2%.
4. Plotly Use Plotly for visualizing the output of tcp probe, as it supports interactive zooming
and exploration of congestion control dynamics. Note: Before plotting, please remove the last
line of the recorded data file if it is incomplete, as this may cause plotting errors.
Scenario 1: TCP Reno, Low Latency
Configure the machine to use the congestion algorithm of TCP Reno and use iperf to emulate a
TCP flow for 180 seconds. In this scenario, set the latency of this link to 80 ms and the packet loss
rate as 0%.
• Q2.1 Plot the congestion window cwnd and slow-start threshold ssthresh as a function of
time. Show both variables in the same graph and include the full duration of the experiment.
(3 pts)
• Q2.2 Briefly discuss the main changes in the plot. Motivate your answer. (2 pts)
Scenario 2: TCP Reno, High Latency
Configure the system to use TCP Reno and use iperf to generate a single TCP flow for 180 seconds.
Emulate a link latency of 400 ms and a packet loss rate of 0%.
• Q2.3 Plot the congestion window cwnd as a function of time for the full duration of the
experiment. (2 pts)
• Q2.4 Compare this graph with the one obtained in Question Q2.1. Highlight the main
differences and explain why they occur. (2 pts)
Lab 1: TCP Congestion Control page 7 of 10
MNS Group, UvA
Scenario 3: TCP Cubic, Low Latency
Configure the system to use TCP cubic and use iperf to generate a single TCP flow for 180 seconds.
Emulate a link latency of 80 ms and a packet loss rate of 0%.
• Q2.5 Plot the congestion window cwnd and slow-start threshold ssthresh as a function of
time. Show both variables in the same graph and include the full duration of the experiment.
(3 pts)
• Q2.6 Compare this graph with the one obtained in Question Q2.1. Discuss the major differ-
ences between TCP Cubic and TCP Reno under low-latency conditions. (2 pts)
Scenario 4: Cubic, High Latency
Configure the system to use TCP Cubic and use iperf to generate a single TCP flow for 180 seconds.
Emulate a link latency of 500 ms and a packet loss rate of 0%.
• Q2.7 Plot the congestion window (cwnd) and slow-start threshold (ssthresh) as a function of
time. Show both variables in the same graph and include the full duration of the experiment.
(2 pts)
• Q2.8 Compare this plot with the one obtained in Question Q2.3. Highlight the main differ-
ences and explain why they occur. (2 pts)
Scenario 5: DCTCP, Low Latency
Configure the system to use DCTCP as the congestion control algorithm and use iperf to generate
a single TCP flow for 180 seconds. Emulate a low-latency link with a one-way delay of 80 ms and
enable Explicit Congestion Notification (ECN). Packet loss rate should be set to 0%.
Note: you may modify, create, or find, a new vm box. Since ns327 box does not have DCTCP in
kernel.
• Q2.9 Plot the congestion window (cwnd) and slow-start threshold (ssthresh) as a function of
time. Show both variables in the same graph and include the full duration of the experiment.
(2 pts)
• Q2.10 Compare the observed behavior with TCP Reno or TCP Cubic under the same low-
latency conditions. Discuss how ECN feedback influences congestion window evolution. (2
pts)
Scenario 6: DCTCP, High Latency
Configure the system to use DCTCP and use iperf to generate a single TCP flow for 180 seconds.
Emulate a high-latency link with a one-way delay of 400 ms. ECN must be enabled and packet loss
rate should be set to 0%.
Lab 1: TCP Congestion Control page 8 of 10
MNS Group, UvA
• Q2.11 Plot the congestion window (cwnd) as a function of time for the full duration of the
experiment. (2 pts)
• Q2.12 Compare this TCP Reno, High Latency. Highlight differences (e.g. in stability, oscil-
lation, and responsiveness), and relate them to the design goals of DCTCP. (2 pts)
Notes: The following exercises are bonus tasks and will not be included in the assignment score/re-
sults. You may choose to complete them optionally.
[BONUS] Task 3: QUIC Transport Experiment
This optional task introduces QUIC, a modern transport protocol that integrates transport-layer
functionality in user space and encrypts most transport-layer metadata. QUIC is the transport
protocol underlying HTTP/3.
Unlike TCP, where congestion control is implemented inside the operating system kernel, QUIC
implements congestion control in user space as part of the application. This design enables faster
protocol evolution and easier experimentation with congestion control algorithms, but also limits
traditional kernel-level observability.
In this task, you will explore QUIC behavior from an end-to-end perspective using a container-
ized experimental setup and compare it qualitatively with TCP-based transport experiments from
Task 2.
Experimental setup. We provide a client–server QUIC setup based on the open-source aioquic
implementation.† The setup consists of:
• A QUIC server container that streams bulk data to a client using HTTP/3.
• A QUIC client container that measures throughput over time.
• A dedicated Docker bridge network connecting the two containers.
QUIC protocol events are logged using the standardized qlog format. These logs can be visualized
using qvis, a browser-based QUIC visualization tool‡. Note: Alternatively, you may process the
qlog files yourself and implement a custom parser to extract and plot relevant metrics, following
the same approach used in the previous task.
Network conditions are emulated using tc netem on the container network interfaces.
Tasks. Run a single long-lived QUIC flow between the client and server containers. The QUIC
transfer is initiated automatically when the containers are started (i.e., when running the Docker
Compose setup). Analyze the generated qlog traces using qvis to visualize the behavior under the
following artificial bottleneck and network impairment scenario:
†https://github.com/aiortc/aioquic
‡https://github.com/quiclog/qvis
Lab 1: TCP Congestion Control page 9 of 10
MNS Group, UvA
• a fixed one-way propagation delay of 50 ms,
• a bottleneck bandwidth of 10 Mbit/s, and
• a small finite queue at the bottleneck, corresponding to a buffer capacity of approximately
64 KB (with a maximum latency of 200 ms).
Hint 1: The impairment should be applied to the Docker network connecting the two containers
(i.e., the bridge br-quic). You may use Linux traffic control (tc) with a combination of delay and
rate-limiting queueing disciplines to emulate this scenario. Depending on the Docker and Linux
networking implementation, applying tc directly on the bridge may not always affect the container
data path; in that case, applying the impairment to the virtual Ethernet (veth) interfaces attached
to the bridge may be necessary.
Hint 2: tc configuration should use parameters such as delay, rate, burst, latency, and limit
to control propagation delay, bottleneck bandwidth, and buffer capacity.
• BQ2.5 – QUIC connection setup. Using the Sequence view in qvis, briefly explain how
a QUIC connection is established. Identify the main phases of the handshake by the packet
types you observe and describe how data transfer begins. Keep your explanation concise and
focus on the signaling flow rather than cryptographic details.
• BQ2.6 – Congestion dynamics and control behavior. Using the qlog visualizations
(e.g., via qvis), analyze the evolution of the round-trip time (min RTT, latest RTT, smoothed
RTT) and congestion-related metrics during the QUIC transfer under the configured network
impairment scenario. If you use qvis, you will see these plots in the Congestion tab.
In your analysis, discuss:
– how the congestion window evolves over time,
– how round-trip time (RTT) changes in relation to congestion events,
– whether RTT inflation or sudden RTT spikes can be observed, and
– how loss events affect the congestion window.
Based on these observations, explain what type of congestion control mechanism is imple-
mented by the QUIC stack used in this experiment.
Lab 1: TCP Congestion Control page 10 of 10