---
title: Những quan niệm sai
source: content/T1-thermal-physics/14-statistics/06-stt-misconceptions.md
source_hash: "270d4e4f"
translator: agent
reviewed_by: ""
---

Đếm thì trông dễ, và đường cong của các tốc độ trông giống mọi đường cong khác. Cả hai đều làm người ta lạc lối. Dưới đây là sáu ý nghĩ phổ biến về chương này, kèm bằng chứng bác bỏ từng ý.

::: misconception mis:stt-one-speed (Mọi phân tử của một chất khí có cùng tốc độ)
Một chất khí có một nhiệt độ, nhưng các phân tử của nó có đủ mọi tốc độ. Trong khí nitơ ở \qty{300}{K}, tốc độ dễ gặp nhất là \qty{422}{m/s}, vậy mà cứ 22 phân tử thì có một phân tử nhanh hơn gấp đôi chừng ấy (@sec:stt-maxwell-boltzmann). Miller và Kusch đã thấy điều đó với các nguyên tử. Phía sau cái trống của @xp:stt-miller-kusch, họ gặp những nguyên tử chỉ có một phần ba tốc độ ở đỉnh, và những nguyên tử nhanh hơn đỉnh nhiều. Ngay cả khi mọi phân tử xuất phát với cùng một tốc độ, chỉ vài va chạm mỗi phân tử là các tốc độ đã tản ra.
:::

::: misconception mis:stt-counts-molecules (Con số dưới dấu lôgarit đếm các phân tử)
Số trạng thái vi mô $\Omega$ đếm số cách, không đếm số vật. Mười đồng xu cho năm mặt ngửa theo 252 cách. Một mol nitơ trong phòng bạn có $6 \times 10^{23}$ phân tử và entropy \qty{191.6}{J/K} [@chase1998]. Vậy $\ln\Omega = S/k_\mathrm{B} = 1{,}4 \times 10^{25}$, và $\Omega$ là một con số có $6 \times 10^{24}$ chữ số. Chính vì thế mới cần tới lôgarit (@sec:stt-boltzmann-entropy).
:::

::: misconception mis:stt-wants-disorder (Tự nhiên thích sự hỗn độn)
Tự nhiên chẳng thích gì cả. Mỗi trạng thái vi mô của một hệ cô lập có xác suất như mọi trạng thái khác, kể cả những trạng thái ngăn nắp. Khay có 100 mặt ngửa và một khay cụ thể có 50 mặt ngửa có xác suất bằng nhau (@sec:stt-microstates). Ta chỉ thấy những khay lẫn lộn vì cứ mỗi khay ngăn nắp lại có $10^{29}$ khay như thế.
:::

::: misconception mis:stt-peak-is-mean (Tốc độ dễ gặp nhất là tốc độ trung bình)
Điều đó đúng nếu hai bên đỉnh của đường cong giống nhau. Nhưng bên trái nó dừng ở số không, còn bên phải nó có một cái đuôi dài. Cái đuôi kéo tốc độ trung bình lên $1{,}128\,v_\mathrm{p}$, và kéo tốc độ căn quân phương lên $1{,}225\,v_\mathrm{p}$ (@sec:stt-maxwell-boltzmann). Năng lượng đi theo tốc độ cuối cùng trong ba tốc độ ấy, nên $\tfrac12mv_\mathrm{p}^2$ chỉ bằng $k_\mathrm{B}T$ chứ không phải $\tfrac32k_\mathrm{B}T$.
:::

::: misconception mis:stt-molecule-temperature (Phân tử nhanh là phân tử nóng)
Một phân tử riêng lẻ có tốc độ và năng lượng, nhưng nó không có nhiệt độ. Nhiệt độ là độ dốc của một entropy, và nó thuộc về một vật có rất nhiều phần (@sec:stt-boltzmann-entropy). @fig:stt-one-molecule theo dõi một phân tử qua 60 va chạm. Tốc độ của nó nhảy từ chậm sang nhanh rồi trở lại, trong khi nhiệt độ của chất khí vẫn ở nguyên chỗ cũ. Qua một thời gian dài, phân tử ấy đi hết cả đường cong.
:::

::: figure fig:stt-one-molecule {fig=t1-14-one-molecule width=0.95}
Một phân tử trong một chất khí ở nhiệt độ không đổi, lấy từ một mô phỏng. Tốc độ của nó, tính theo đơn vị $v_\mathrm{p}$, thay đổi sau mỗi va chạm. Đường đứt nét là tốc độ căn quân phương của chất khí. Đường ấy không nhúc nhích.
:::

::: misconception mis:stt-beam-is-gas (Chùm phân tử bay ra từ một lỗ là một mẫu công bằng của chất khí)
Các phân tử nhanh tới lỗ thường xuyên hơn các phân tử chậm. Theo @der:stt-beam, chùm chứa $vf(v)$ chứ không phải $f(v)$ (@sec:stt-miller-kusch). Trung bình mỗi phân tử của chùm mang $2k_\mathrm{B}T$, nhiều hơn một phần ba so với các phân tử trong lò (@exr:stt-stern). Otto Stern đã mắc vào cái bẫy này năm 1920, và Einstein chỉ nó ra cho ông [@toennies2011].
:::
