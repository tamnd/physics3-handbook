---
title: Những sai lầm thường gặp về ánh sáng và kính thiên văn
source: content/A1-astronomy/04-light-and-telescopes/07-tel-misconceptions.md
source_hash: "368f12d9"
translator: agent:m1ch12
reviewed_by: ""
---

Ánh sáng từ bầu trời và các kính thiên văn thu nó đi kèm nhiều ý nghĩ sai. Mỗi khung dưới đây nêu một ý nghĩ thường gặp, nói vì sao nó sai và chỉ ra mục giải quyết nó.

::: misconception mis:tel-magnify (Kính thiên văn dùng để phóng đại)
"Kính thiên văn tốt nhất là kính phóng đại nhiều nhất." Độ phóng đại của một kính thiên văn do thị kính quyết định, và một thị kính mới có thể nâng nó lên bao nhiêu tùy ý. Vì vậy nó nói rất ít về kính thiên văn, và một độ phóng đại lớn cũng phóng to vết nhòe của không khí [@fraknoi2022, Section 6.1]. Các ngôi sao vẫn là những điểm sáng ở mọi độ phóng đại. Hai việc chính của một kính thiên văn là gom ánh sáng và phân giải các chi tiết nhỏ. Một gương rộng $\qty{8.4}{m}$ gom ánh sáng nhiều gấp 1,44 triệu lần một con mắt có đồng tử rộng $\qty{7}{mm}$. Theo @eq:tel-gain, nó cho thấy những ngôi sao mờ hơn 15,4 cấp sao, @sec:tel-light-gathering.
:::

::: misconception mis:tel-magnitude-bigger (Cấp sao lớn hơn nghĩa là sao sáng hơn)
"Một ngôi sao cấp 2 sáng hơn một ngôi sao cấp 1." Thang cấp sao chạy theo chiều ngược lại. Theo @eq:tel-magnitude-difference, một cấp sao lớn hơn nghĩa là một thông lượng nhỏ hơn, và các ngôi sao sáng nhất có cấp sao âm. Sao Thiên Lang có cấp sao nhìn thấy $-1{,}46$ và sao Bắc Cực $2{,}02$ [@hoffleit1991]. Sao Bắc Cực có con số lớn hơn, nhưng sao Thiên Lang gửi đến chúng ta nhiều ánh sáng gấp $10^{0{,}4 \times 3{,}48} = 24{,}7$ lần, @sec:tel-magnitudes.
:::

::: misconception mis:tel-twinkle (Các ngôi sao nhấp nháy vì ánh sáng của chúng đập theo nhịp)
"Một ngôi sao nhấp nháy vì nó chập chờn như một ngọn lửa." Ánh sáng của một ngôi sao đều đặn, và sự nhấp nháy đến từ không khí. Những ô không khí rộng từ vài xentimét đến một hai mét, ấm hơn hoặc lạnh hơn không khí xung quanh, trôi theo gió và làm ánh sáng lệch đi một chút. Một ngôi sao ở xa đến mức ánh sáng của nó tới mắt thành một chùm tia mảnh, và các ô chuyển động làm nó lệch vào mắt rồi lệch ra khỏi mắt. Một hành tinh có một đĩa nhỏ, và nhiều chùm tia từ nó tới mắt. Khi một chùm trượt đi, các chùm khác vẫn tới, nên một hành tinh sáng đều hơn, @fig:tel-mis-twinkle. Ở trên không khí, các ngôi sao không nhấp nháy [@fraknoi2022, Sections 6.2 and 6.5]. Chính các ô đó làm nhòe ảnh của các kính thiên văn lớn trên mặt đất, @sec:tel-resolution.
:::

::: figure fig:tel-mis-twinkle {fig=a1-04-mis-twinkle width=0.9}
(a) Ánh sáng của một ngôi sao tới mắt thành một chùm tia mảnh. Các ô không khí chuyển động làm nó lệch đi, và có lúc nó trượt khỏi mắt (nét đứt): ngôi sao nhấp nháy. (b) Một hành tinh có một đĩa nhỏ, và nhiều chùm tia tới mắt. Khi một chùm trượt đi, các chùm khác vẫn tới. Không theo tỉ lệ.
:::

::: misconception mis:tel-space-closer (Kính thiên văn lên không gian để ở gần các ngôi sao hơn)
"Một kính thiên văn trong không gian thấy rõ hơn vì nó gần các ngôi sao hơn." Hubble quay quanh ở độ cao $\qty{483}{km}$ trên mặt đất [@nasahubble2026]. Ngôi sao gần nhất ngoài Mặt Trời, Alpha Centauri, cách xa 4,4 năm ánh sáng, $\qty{4.16e13}{km}$ [@fraknoi2022]. Vì vậy quỹ đạo đưa Hubble lại gần hơn một phần $9 \times 10^{10}$, @fig:tel-mis-closer. Ngay cả JWST ở L2, cách $\qty{1.5e6}{km}$, cũng chỉ được ít hơn một phần 20 triệu. Các kính thiên văn lên không gian để ở trên không khí, thứ hấp thụ phần lớn các dải (@sec:tel-across-spectrum), làm nhòe ảnh và phát sáng trong hồng ngoại.
:::

::: figure fig:tel-mis-closer {fig=a1-04-mis-closer width=0.9}
Các khoảng cách tính từ mặt đất trên một thang lôgarit: Hubble ở $\qty{483}{km}$, Mặt Trăng ở $\qty{384400}{km}$, điểm L2, nơi JWST quay quanh, ở $\qty{1.5e6}{km}$, Mặt Trời ở $\qty{1}{au}$ và Alpha Centauri ở 4,4 năm ánh sáng.
:::

::: misconception mis:tel-inverse-distance (Ánh sáng sao giảm theo khoảng cách)
"Một ngôi sao xa gấp đôi trông sáng bằng một nửa." Ánh sáng của một ngôi sao trải ra trên một mặt cầu, và diện tích của mặt cầu tăng theo bình phương bán kính của nó. Vì vậy theo @eq:tel-inverse-square, thông lượng giảm theo $1/r^2$. Một ngôi sao xa gấp đôi gửi tới một phần tư thông lượng, không phải một nửa. Tính theo cấp sao, nó mờ hơn $2{,}5\log_{10} 4 = 1{,}505$, gấp đôi con số $0{,}753$ mà một sự giảm theo $1/r$ sẽ cho. Xa gấp mười lần nghĩa là một phần trăm thông lượng, mờ hơn 5 cấp sao, @sec:tel-flux-and-luminosity.
:::

::: misconception mis:tel-radio-sound (Kính thiên văn vô tuyến nghe âm thanh)
"Một kính thiên văn vô tuyến nghe các âm thanh của không gian." Âm thanh là một sóng áp suất trong một môi trường. Trong không khí ở $\qty{20}{°C}$ nó đi với tốc độ $\qty{343}{m/s}$ (@sec:stw-air-columns), và nó không thể đi qua không gian trống. Sóng vô tuyến là sóng điện từ, giống ánh sáng nhưng có bước sóng dài hơn, và chúng đi qua không gian trống với tốc độ $c$ (@sec:emw-spectrum). Một kính thiên văn vô tuyến đo điện trường của sóng, @fig:tel-mis-radio-sound. Một chiếc rađiô biến một tín hiệu được mã hóa trên sóng thành âm thanh trong loa của nó. Các sóng vô tuyến từ không gian không mang mã nào như vậy, và nếu biến thành âm thanh chúng sẽ là một tiếng rè xì xào [@fraknoi2022, Section 6.4].
:::

::: figure fig:tel-mis-radio-sound {fig=a1-04-mis-radio-sound width=0.9}
(a) Âm thanh là một sóng áp suất trong không khí: không khí bị nén và giãn, và sóng đi với tốc độ $\qty{343}{m/s}$. (b) Sóng vô tuyến là một sóng điện từ: một điện trường biến đổi trong không gian trống và đi với tốc độ $c$. Không theo tỉ lệ.
:::
