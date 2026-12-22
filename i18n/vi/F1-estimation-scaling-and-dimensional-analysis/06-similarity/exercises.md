---
title: "Bài tập"
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/exercises.md
source_hash: "59722ed7"
translator: agent:f1
reviewed_by: ""
---

## Đồng dạng và các nhóm

::: exercise exr:smy-scale-ratios {level=1 kind=derivation}
Một mô hình có hệ số tỉ lệ $\lambda$ có cùng $\mathrm{Fr}$ với vật thật, trong cùng một chất lưu và dưới cùng một $g$. Hãy chứng tỏ rằng, so với trên vật thật, mọi thời gian của mô hình ngắn hơn $\lambda^{1/2}$ lần và mọi lưu lượng thể tích trên giây nhỏ hơn $\lambda^{5/2}$ lần. Hãy chứng tỏ thêm rằng mọi lực nhỏ hơn $\lambda^{3}$ lần và mọi công suất nhỏ hơn $\lambda^{7/2}$ lần.
:::

::: exercise exr:smy-spillway {level=2 kind=computation}
Một mô hình của một con đập có đập tràn có $\lambda = 36$ (@fig:smy-exr-spillway). Trọng lực và mặt thoáng quyết định dòng chảy, nên mô hình có cùng $\mathrm{Fr}$ với con đập. Trong mô hình, $\qty{0.050}{m^3/s}$ nước chảy qua đỉnh đập, nước đi từ đỉnh đập đến khối chắn ở chân đập mất 2,0 s, và nó đẩy lên khối chắn với lực 15 N. (a) Hãy tìm ba giá trị đó cho con đập. (b) Vì sao mô hình không được nhỏ hơn nhiều, ngay cả khi bể quá ngắn để chứa nó?
:::

::: figure fig:smy-exr-spillway {fig=f1-06-exr-spillway width=1}
Mô hình của một con đập có đập tràn, vẽ theo mặt cắt, cho @exr:smy-spillway. Không theo tỉ lệ.
:::

::: exercise exr:smy-three-re {level=1 kind=estimation}
Hãy tìm $\mathrm{Re}$ cho ba trường hợp sau. (a) Một giọt mưa đường kính 2,0 mm rơi với tốc độ 6,5 m/s trong không khí. (b) Một người đi xe đạp dài 1,7 m chạy với tốc độ 10 m/s trong không khí. (c) Một hồng cầu 8 µm chuyển động với tốc độ 1 mm/s trong huyết tương có $\nu = \qty{1.2e-6}{m^2/s}$. Hãy dùng $\nu$ của không khí trong @sec:smy-reynolds. Với mỗi trường hợp, hãy nói lực nào thắng.
:::

::: exercise exr:smy-honey-swimmer {level=2 kind=estimation}
Một người bơi dài 1,8 m bơi trong một bể mật ong có $\nu = \qty{7e-3}{m^2/s}$. (a) Người bơi phải bơi với tốc độ nào để có $\mathrm{Re}$ của vi khuẩn trong @ex:smy-bacterium? (b) Với tốc độ đó, người bơi đi hết một đoạn 1 m của bể mất bao lâu, tính bằng ngày? (c) Kết quả nói gì về cách bơi của một vi khuẩn?
:::

## Tàu và mô hình

::: exercise exr:smy-kayak {level=2 kind=context}
Một thuyền kayak đua dài 5,2 m. (a) Hãy tìm tốc độ thân tàu của nó bằng @eq:smy-hull, tính bằng mét trên giây và bằng hải lí trên giờ. (b) Trong một cuộc đua, nó đạt 5,0 m/s. Hãy tìm $\mathrm{Fr}$ của nó, và so sánh với giá trị ở tốc độ thân tàu. (c) Một thuyền kayak dài và hẹp, nên nó đẩy ít nước sang hai bên và tạo ra sóng nhỏ. Hãy dùng @fig:smy-hull-wave để nói vì sao nó có thể vượt tốc độ thân tàu, trong khi một con tàu rộng nổi nhờ thể tích của nó hiếm khi làm được.
:::

::: exercise exr:smy-ferry-drag {level=3 kind=computation}
Một chiếc phà dài 120 m chạy với tốc độ 10 m/s trong nước biển, với diện tích ướt $\qty{3000}{m^2}$. Một mô hình có $\lambda = 30$ được kéo trong nước ngọt với cùng $\mathrm{Fr}$, và lực cản của nó là 25,0 N. Hãy dùng nước của @ex:smy-froude-method và phương pháp Froude để tìm lực cản và công suất thắng lực cản của chiếc phà. Nếu chuyển toàn bộ lực cản theo $\rho\lambda^{3}$ thì kết quả sai bao nhiêu lần?
:::

## Đi bộ và chèo thuyền

::: exercise exr:smy-mars-walk {level=1 kind=computation}
Gia tốc trọng trường của Sao Hỏa là $\qty{3.71}{m/s^2}$. (a) Hãy dự đoán tốc độ chuyển từ đi bộ sang chạy trên Sao Hỏa cho những người trong @ex:smy-walk-run, ở $\mathrm{Fr} = 0.5$. (b) Hãy dùng @fig:smy-walk-run để nói bạn có cho rằng dự đoán đúng không.
:::

::: exercise exr:smy-rowing-sculls {level=2 kind=data}
Hãy dùng tập dữ liệu `rowing-times`. Trong thuyền đôi chèo đôi và thuyền bốn chèo đôi, mỗi người chèo cầm hai mái chèo, như trong thuyền đơn. (a) Với nam, hãy tìm tốc độ trung bình của thuyền đơn, thuyền đôi và thuyền bốn. (b) Hãy tìm độ dốc của $\log v$ theo $\log n$ từ điểm đầu và điểm cuối. (c) Hãy làm như vậy với nữ. (d) Hãy so sánh hai độ dốc với $\frac{1}{9}$ và với các đường khớp của @fig:smy-rowing. Giả thiết nào của mô hình có thể bị các thuyền mỗi người một mái chèo phá vỡ, nhưng không bị các thuyền chèo đôi phá vỡ?
:::

::: exercise exr:smy-rowing-friction {level=3 kind=derivation}
Thay cho một $C_\mathrm{T}$ không đổi, hãy coi lực cản của một thuyền chèo hoàn toàn là ma sát, với $C_\mathrm{F} \propto \mathrm{Re}^{-1/5}$, một định luật cho lớp rối trên một tấm phẳng. Hãy giữ ba giả thiết còn lại của @sec:smy-rowing. (a) Hãy chứng tỏ rằng $v \propto n^{1/7}$. (b) Hãy so sánh $\frac{1}{7}$ với các đường khớp của @sec:smy-rowing, tính theo độ bất định chuẩn. (c) Người lái của thuyền tám không có trong mô hình. Người lái kéo độ dốc đo được về phía $\frac{1}{7}$ hay ra xa nó?
:::

## Cốc giấy rơi

::: exercise exr:smy-case-height {level=2 kind=computation}
Hãy dùng @eq:smy-cases-speed với các tốc độ giới hạn của @sec:smy-cases-lab (@fig:smy-exr-cases). (a) Sau khi rơi bao xa thì mỗi chồng 1, 4 và 9 cốc đạt 0,99 của $v_\text{t}$ của nó? (b) Chồng 9 cốc phải rơi từ độ cao nào để nó có 0,99 của $v_\text{t}$ tại dải băng dính ở 1,00 m?
:::

::: figure fig:smy-exr-cases {fig=f1-06-exr-cases width=1}
Tốc độ chia cho tốc độ giới hạn theo quãng đường rơi, cho các chồng 1, 4 và 9 cốc giấy, từ @eq:smy-cases-speed. Đường nét đứt đánh dấu 0,99, cho @exr:smy-case-height.
:::

::: exercise exr:smy-case-size {level=2 kind=derivation}
Một bộ cốc giấy thứ hai làm bằng cùng loại giấy, cùng hình dạng, nhưng có đường kính gấp đôi. (a) Khối lượng và diện tích mặt trước của một cốc thay đổi thế nào? (b) Hãy dùng @eq:smy-cases-law để chứng tỏ rằng một cốc lớn và một cốc nhỏ có tốc độ giới hạn gần bằng nhau. (c) Hãy nêu điều kiện về $\mathrm{Re}$ để (b) đúng.
:::
