---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/11-inductance-ac/summary.md
source_hash: "f5d98b03"
translator: agent
reviewed_by: ""
---

- Từ thông của một cuộn dây qua chính các vòng của nó tỉ lệ với dòng điện của nó: $\Phi_B = LI$. Độ tự cảm $L$ phụ thuộc vào hình dạng của cuộn dây. Đơn vị của nó là henry, $\qty{1}{H} = \qty{1}{V s/A}$.
- Một dòng điện biến thiên cho suất điện động $\mathcal{E} = -L\,\mathrm{d}I/\mathrm{d}t$, và điện áp $L\,\mathrm{d}I/\mathrm{d}t$ giữa hai đầu một cuộn dây lí tưởng. Một dòng điện không đổi không cho điện áp, và dòng điện của một cuộn dây không thể nhảy vọt.
- Một ống dây dài có $L = \mu_0N^2A/\ell$. Một cuộn dây ngắn có độ tự cảm nhỏ hơn, theo hệ số Nagaoka. Một cuộn dây hình xuyến có $L = (\mu_0N^2h/2\pi)\ln(b/a)$.
- Hai cuộn dây có hệ số hỗ cảm $M_{21} = \Phi_{21}/I_1$, và một dòng điện biến thiên trong cuộn này sinh ra suất điện động $-M\,\mathrm{d}I_1/\mathrm{d}t$ trong cuộn kia. $M_{12} = M_{21}$, và $M^2 \le L_1L_2$. Hai cuộn dây có chung toàn bộ từ thông, như trong một máy biến áp lí tưởng, đạt tới giới hạn này, và $V_2/V_1 = N_2/N_1$.
- Một mạch RL có hằng số thời gian $\tau = L/R$. Sau khi nối pin, dòng điện tăng theo $(\mathcal{E}/R)(1 - e^{-t/\tau})$. Khi không có pin, nó tắt dần theo $I_0e^{-t/\tau}$.
- Khi dòng điện của một cuộn dây bị ngắt, cuộn dây duy trì nó, và điện áp có thể lên tới hàng nghìn vôn: tia lửa điện ở khoá. Một điốt mắc song song với cuộn dây cho dòng điện một đường đi và ngăn tia lửa điện.
- Một cuộn dây có dòng điện $I$ tích trữ năng lượng $\tfrac12 LI^2$. Năng lượng nằm trong từ trường, với mật độ năng lượng $u_B = B^2/(2\mu_0)$. Một từ trường $\qty{1}{T}$ tích trữ khoảng $\qty{4e5}{J/m^3}$, gấp mười nghìn lần mật độ năng lượng của điện trường lớn nhất trong không khí.
- Trong một mạch LC, điện tích dao động theo $q_0\cos(\omega_0t)$ với $\omega_0 = 1/\sqrt{LC}$, như một vật nặng gắn vào lò xo với $L$ thay cho khối lượng và $1/C$ thay cho độ cứng của lò xo. Năng lượng đi từ tụ điện sang cuộn dây rồi quay lại, và tổng không đổi.
- Một điện trở làm dao động tắt dần với hệ số $\gamma = R/(2L)$. Khi $\gamma < \omega_0$, điện tích dao động bên trong đường bao $e^{-\gamma t}$. Tại $R = 2\sqrt{L/C}$, mạch tắt dần tới hạn và trở về nhanh nhất mà không vượt quá. Một $R$ lớn hơn cho sự trườn về chậm.
- Hệ số phẩm chất $Q = \omega_0L/R$ bằng $2\pi$ nhân với tỉ số giữa năng lượng tích trữ và năng lượng mất đi trong một chu kì. Dao động giảm đi $e$ lần sau $Q/\pi$ chu kì.
- Trong mạch điện xoay chiều, điện áp của cuộn dây sớm pha hơn dòng điện một phần tư chu kì, còn điện áp của tụ điện trễ pha một phần tư chu kì. Điện kháng của chúng là $X_L = \omega L$ và $X_C = 1/(\omega C)$.
- Một tín hiệu $A\cos(\omega t + \varphi)$ có phasor $Ae^{i\varphi}$. Các tổng trở là $R$, $i\omega L$ và $1/(i\omega C)$, và chúng ghép với nhau như các điện trở. Các điện áp cùng tần số cộng với nhau như các phasor, không như các con số.
- Một mạch RLC nối tiếp có $Z = R + i(\omega L - 1/(\omega C))$, và dòng điện $V_0/|Z|$ trễ pha so với nguồn một góc $\varphi$, với $\tan\varphi = X/R$. Khi cộng hưởng, $\omega_0 = 1/\sqrt{LC}$, $Z = R$, và tụ điện có điện áp gấp $Q$ lần điện áp của nguồn.
- Các điểm nửa công suất là $\sqrt{\omega_0^2 + \gamma^2} \pm \gamma$, và độ rộng dải là $\Delta\omega = R/L = \omega_0/Q$. Tại đó dòng điện lệch pha $45^\circ$ so với nguồn.
- Giá trị hiệu dụng của một sóng sin bằng biên độ của nó chia cho $\sqrt{2}$. Công suất trung bình là $P = V_\mathrm{rms}I_\mathrm{rms}\cos\varphi$, và hệ số công suất của một mạch nối tiếp là $\cos\varphi = R/|Z|$. Một cuộn dây hay một tụ điện lí tưởng không nhận công suất trung bình nào.
- Một máy biến áp lí tưởng có $I_2/I_1 = N_1/N_2$. Một máy thật mất công suất trong dây đồng, trong dòng điện xoáy và hiện tượng từ trễ của lõi, và qua từ thông rò. Lưới điện truyền tải công suất ở điện áp cao, vì hao phí của một đường dây tỉ lệ với bình phương dòng điện của nó.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | độ tự cảm của một cuộn dây | @sec:lac-inductance |
| $\Phi_B$ | từ thông qua mọi vòng của một cuộn dây | @sec:lac-inductance |
| $\Phi_1$ | từ thông qua một vòng | @sec:lac-inductance |
| $M$, $M_{21}$ | hệ số hỗ cảm của hai cuộn dây | @sec:lac-inductance |
| $\mathcal{E}$ | một suất điện động | @sec:lac-inductance |
| $N$ | số vòng của một cuộn dây | @sec:lac-inductance |
| $\tau$ | hằng số thời gian $L/R$ của một mạch RL | @sec:lac-lr |
| $I_\mathrm{f}$ | dòng điện cuối của một mạch RL | @sec:lac-lr |
| $u_B$ | mật độ năng lượng từ trường | @sec:lac-energy |
| $\omega_0$ | tần số góc $1/\sqrt{LC}$ của một mạch LC | @sec:lac-lc |
| $\gamma$ | hệ số tắt dần $R/(2L)$ của một mạch RLC | @sec:lac-lc |
| $\omega_\mathrm{d}$ | tần số góc của một dao động tắt dần | @sec:lac-lc |
| $s$ | một tốc độ trong nghiệm $e^{st}$ của một mạch điện | @sec:lac-lc |
| $Q$ | hệ số phẩm chất của một mạch cộng hưởng | @sec:lac-lc |
| $R_\mathrm{c}$ | điện trở tới hạn $2\sqrt{L/C}$ | @sec:lac-lc |
| $X_L$, $X_C$ | điện kháng của một cuộn dây và của một tụ điện | @sec:lac-ac |
| $X$ | điện kháng $\omega L - 1/(\omega C)$ của một mạch nối tiếp | @sec:lac-ac |
| $Z$ | tổng trở phức | @sec:lac-ac |
| $\hat{V}$, $\hat{I}$ | phasor của một điện áp và của một dòng điện | @sec:lac-ac |
| $V_0$, $I_0$ | biên độ của một điện áp và của một dòng điện | @sec:lac-ac |
| $\varphi$ | góc mà dòng điện trễ pha so với điện áp | @sec:lac-ac |
| $\omega_\pm$ | các điểm nửa công suất của một cộng hưởng | @sec:lac-ac |
| $\Delta\omega$ | độ rộng dải của một cộng hưởng | @sec:lac-ac |
| $p$ | công suất tức thời | @sec:lac-power |
| $P$ | công suất trung bình | @sec:lac-power |
| $V_\mathrm{rms}$, $I_\mathrm{rms}$ | giá trị hiệu dụng của một điện áp và của một dòng điện | @sec:lac-power |
| $k$ | phần từ thông của cuộn sơ cấp đi qua cuộn thứ cấp | @sec:lac-transformer-lab |
