---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/08-ftr-misconceptions.md
source_hash: "b9fcda64"
translator: agent
reviewed_by: ""
---

Sáu ý sai về phép biến đổi, về nhiễu xạ và về mẫu khá phổ biến, nên mỗi ý dưới đây đi kèm bằng chứng bác bỏ nó.

::: misconception mis:ftr-real-signal (Tín hiệu thực thì có biến đổi thực)
Tín hiệu thực có biến đổi mà giá trị tại $\omega$ và $-\omega$ là liên hợp phức của nhau (@eq:ftr-real). Biến đổi chỉ thực khi tín hiệu còn chẵn theo $t$. Hàm tắt dần $e^{-\gamma t}$ từ $t = 0$ có biến đổi $1/(\gamma + i\omega)$, là số phức tại mọi $\omega \ne 0$ (@sec:ftr-pulses). Làm trễ xung chẵn thì biến đổi thực của xung nhân thêm $e^{-i\omega t_0}$ (@eq:ftr-shift): độ lớn giữ nguyên còn pha quay đi.
:::

::: misconception mis:ftr-burst-one-frequency (Đoạn âm một tần số chỉ chứa đúng tần số đó)
Âm \qty{1.0}{kHz} kéo dài \qty{2.0}{ms} có phổ với các điểm không đầu tiên tại \qty{0.5}{kHz} và \qty{1.5}{kHz} (@exr:ftr-predict-check). Chỉ âm kéo dài mãi mới có đúng một tần số. Quy tắc điều biến @eq:ftr-modulation ở @sec:ftr-rules dời phổ của hình chữ nhật bao đoạn âm tới $\pm\qty{1.0}{kHz}$. Đoạn âm càng ngắn thì phổ ấy càng rộng.
:::

::: misconception mis:ftr-width-rule-quantum (Quy tắc độ rộng là định luật của vật lí lượng tử)
Quy tắc $\Delta t\,\Delta\omega \ge 1/2$ là tính chất của phép biến đổi, đúng cho mọi xung âm thanh, ánh sáng hay điện áp (@sec:ftr-widths). Chứng minh chỉ dùng quy tắc đạo hàm, đồng nhất thức Parseval và bất đẳng thức Cauchy-Schwarz. Vì thế xung laser \qty{10}{fs} cần dải \qty{44.1}{THz}. Cơ học lượng tử mượn quy tắc này khi mô tả hạt bằng sóng, và khi đó hằng số $\hbar$ biến số sóng thành động lượng.
:::

::: misconception mis:ftr-narrow-slit-narrow-pattern (Khe hẹp hơn cho hình hẹp hơn)
Hình của khe rộng $d$ có các chỗ tối cách nhau $\lambda L/d$ trên tường (@eq:ftr-slit ở @sec:ftr-diffraction). Thu hẹp khe một nửa làm khoảng cách tăng gấp đôi, đó là quy tắc co giãn @eq:ftr-scaling trong không gian: lỗ mở hẹp có biến đổi rộng. Lỗ kim làm ánh sáng loe thành đĩa rộng, còn chùm tia rộng thì vẫn hẹp (@eq:ftr-beam-spread).
:::

::: misconception mis:ftr-hair-opposite (Sợi tóc cho hình ngược với khe, tối ở nơi khe sáng)
Theo @eq:ftr-babinet, biên độ sau sợi tóc bằng chùm tia trừ biên độ của khe. Chùm tia chỉ thêm vết hẹp ở giữa. Xa vết ấy, sợi tóc và khe có cùng $|\tilde{a}|^2$, vì dấu trừ không đổi giá trị bình phương (@fig:ftr-babinet). Vậy sợi tóc có cùng các chỗ tối như khe, và bài thực hành ở @sec:ftr-hair-lab dùng chính các chỗ tối ấy.
:::

::: misconception mis:ftr-samples-lose-between (Mẫu luôn làm mất những gì xảy ra giữa chúng)
Tín hiệu không có tần số nào bằng hoặc cao hơn nửa tần số lấy mẫu thì được các mẫu xác định tại mọi thời điểm, qua @eq:ftr-reconstruction. Cái mà các mẫu làm mất là phần phổ trên nửa tần số lấy mẫu, phần này gập ngược vào dải (@sec:ftr-sampling). Với xung Gauss lấy mẫu theo bước $\sigma$, tổng các mẫu cho diện tích tới $5 \times 10^{-9}$ (@ex:ftr-gauss-sampling).
:::
