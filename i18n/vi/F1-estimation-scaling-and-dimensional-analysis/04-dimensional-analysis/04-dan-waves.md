---
title: "Sóng trên dây và trên mặt nước"
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/04-dan-waves.md
source_hash: "c28c9242"
translator: agent:f1
reviewed_by: ""
---

Một sóng mang một hình dạng đi dọc theo một sợi dây hoặc trên mặt nước với tốc độ $v$. Phương pháp Rayleigh tìm cách $v$ phụ thuộc vào các đại lượng kéo môi trường trở lại và vào quán tính của môi trường.

## Sóng trên dây

Một sợi dây chịu lực căng $F$ có khối lượng $\mu$ trên một đơn vị độ dài. Lực căng kéo một đoạn bị uốn cong trở về đường thẳng, và khối lượng làm chậm chuyển động của đoạn đó (@fig:dan-string). Hãy thử $v = C F^{x} \mu^{y}$, với $\dim F = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ và $\dim \mu = \mathsf{M}\mathsf{L}^{-1}$. Các phương trình là
$$ \mathsf{M}:\ x + y = 0, \qquad \mathsf{L}:\ x - y = 1, \qquad \mathsf{T}:\ -2x = -1 , $$
nên $x = \frac{1}{2}$, $y = -\frac{1}{2}$ và $v = C\sqrt{F/\mu}$. Tập Dao động và Sóng (M2) giải phương trình của sợi dây và tìm được $C = 1$. Một sợi dây căng hơn truyền sóng nhanh hơn, và một sợi dây nặng hơn truyền sóng chậm hơn.

::: figure fig:dan-string {fig=f1-04-string width=0.8}
Một xung trên một sợi dây chịu lực căng $F$, với khối lượng $\mu$ trên một đơn vị độ dài. Lực căng ở hai đầu của một đoạn bị uốn cong kéo đoạn đó trở về đường thẳng, và xung chuyển động với tốc độ $v$.
:::

::: example ex:dan-string (Tốc độ trên một dây đàn guitar)
Một sợi dây có $\mu = \qty{1.50}{g/m}$ và lực căng $F = \qty{60.0}{N}$. Tìm tốc độ của một sóng trên dây, với $C = 1$.

*Đơn vị.* $\mu = \qty{1.50e-3}{kg/m}$.

*Tốc độ.* $v = \sqrt{60.0/(1.50 \times 10^{-3})} = \sqrt{40\,000} = 200$ m/s.

*Kiểm tra.* $\dim\sqrt{F/\mu} = (\mathsf{M}\mathsf{L}\mathsf{T}^{-2}/\mathsf{M}\mathsf{L}^{-1})^{1/2} = \mathsf{L}\mathsf{T}^{-1}$, một tốc độ.
:::

## Sóng trên mặt nước

Một sóng trên biển có bước sóng $\lambda$, khoảng cách từ một đỉnh sóng đến đỉnh tiếp theo. Hãy xét nước sâu hơn nửa bước sóng, để độ sâu không có vai trò gì. Trọng lực kéo một đỉnh sóng trở xuống, nên danh sách có $g$, $\lambda$ và khối lượng riêng $\rho$ của nước. Chỉ $\rho$ có thứ nguyên $\mathsf{M}$, nên số mũ của nó bằng không, như với khối lượng của quả nặng. Tốc độ duy nhất mà $g$ và $\lambda$ tạo ra là $\sqrt{g\lambda}$, nên
$$ v = C\sqrt{g\lambda} . $$
Sóng dài nhanh hơn sóng ngắn. Một con sóng lừng dài 100 m vượt qua những con sóng vụn dài 10 m.

Các gợn sóng nhỏ được kéo trở lại bởi sức căng bề mặt $\gamma_\mathrm{s}$ của nước, một lực trên một đơn vị độ dài, với $\dim\gamma_\mathrm{s} = \mathsf{M}\mathsf{T}^{-2}$. Bây giờ danh sách là $\gamma_\mathrm{s}$, $\rho$ và $\lambda$, và phương pháp cho $v = C\sqrt{\gamma_\mathrm{s}/(\rho\lambda)}$. Gợn sóng ngắn nhanh hơn gợn sóng dài, ngược với sóng trọng lực.

Lí thuyết đầy đủ cộng bình phương của hai tốc độ [@lighthill2001]:
$$ v^{2} = \frac{g\lambda}{2\pi} + \frac{2\pi\gamma_\mathrm{s}}{\rho\lambda} . $$ {#eq:dan-water}
Mỗi số hạng có dạng mà phương pháp đã tìm được, với một hằng số mà phương pháp không tìm được. Tập Dao động và Sóng (M2), Chương 10, dùng hệ thức này. Với nước ở 20 °C, lấy $\gamma_\mathrm{s} = \qty{0.0728}{N/m}$ và $\rho = \qty{998}{kg/m^3}$, như ở đó.

::: example ex:dan-ocean-wave (Tốc độ của một con sóng lừng)
Tìm tốc độ của một sóng trọng lực dài 100 m trên nước sâu hơn 50 m, với $g = \const{g_n}$.

*Phương pháp với $C = 1$.* Với $C = 1$, $\sqrt{g\lambda} = \sqrt{9.80665 \times 100} = 31.3$ m/s.

*Có hằng số.* Số hạng thứ nhất của @eq:dan-water cho $C = 1/\sqrt{2\pi} = 0.399$. Vậy $v = 0.399 \times 31.3 = 12.5$ m/s, tức là 45 km/h. Số hạng thứ hai thêm vào ít hơn một phần triệu ở bước sóng này.
:::

Hằng số ở đây không gần 1. Phương pháp cho dạng của một định luật và tỉ số của hai tốc độ, nhưng một ước lượng với $C = 1$ có thể sai một thừa số 2,5.

## Nơi hai loại gặp nhau

Hai số hạng của @eq:dan-water bằng nhau ở một bước sóng (@fig:dan-water-waves). Phân tích thứ nguyên tìm được thang của bước sóng này. Từ $g$, $\gamma_\mathrm{s}$ và $\rho$, độ dài duy nhất là $\sqrt{\gamma_\mathrm{s}/(\rho g)}$, bằng 2,73 mm với nước. Các sóng dài hơn nhiều so với độ dài này là sóng trọng lực, và các sóng ngắn hơn nhiều là gợn sóng.

::: example ex:dan-ripples (Bước sóng tại đó hai số hạng bằng nhau)
Dùng @eq:dan-water để tìm bước sóng tại đó hai số hạng bằng nhau với nước.

*Cho chúng bằng nhau.* $g\lambda/(2\pi) = 2\pi\gamma_\mathrm{s}/(\rho\lambda)$ cho $\lambda^{2} = 4\pi^{2}\gamma_\mathrm{s}/(\rho g)$.

*Bước sóng.* $\lambda = 2\pi\sqrt{\gamma_\mathrm{s}/(\rho g)} = 17.1$ mm.

*Kiểm tra.* Đáp số là thang độ dài của phương pháp nhân với $2\pi$. Ở bước sóng này, tốc độ là nhỏ nhất mà một sóng trên mặt nước có thể có, 0,231 m/s.
:::

::: figure fig:dan-water-waves {fig=f1-04-water-waves width=1 interactive=dan-water-waves}
Tốc độ của sóng trên mặt nước theo bước sóng, trên các trục log-log. Các đường nét đứt là hai số hạng của @eq:dan-water: gợn sóng, có độ dốc $-1/2$, và sóng trọng lực, có độ dốc $1/2$. Đường cong là hệ thức đầy đủ. Điểm thấp nhất của nó nằm ở bước sóng tại đó hai đường thẳng cắt nhau.
:::

::: check chk:dan-waves
1. Lực căng của một sợi dây được tăng lên 4 lần. Tốc độ của sóng trên dây thay đổi theo thừa số nào?
2. Một sóng trọng lực trên biển có bước sóng gấp 4 lần bước sóng của một sóng khác. Sóng nào nhanh hơn, và nhanh hơn theo thừa số nào?
3. Tại sao khối lượng riêng của nước không thể có mặt trong tốc độ của sóng trọng lực?
:::
