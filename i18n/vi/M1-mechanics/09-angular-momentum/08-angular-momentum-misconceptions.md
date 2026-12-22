---
title: Những quan niệm sai về mômen động lượng
source: content/M1-mechanics/09-angular-momentum/08-angular-momentum-misconceptions.md
source_hash: "f4ea399c"
translator: agent:m1ch09
reviewed_by: ""
---

Bạn nhìn thấy một quả bóng bay nhanh, nhưng không nhìn thấy mômen động lượng của nó. Nó là một vectơ, nó phụ thuộc vào điểm được chọn, và nó thường biến thiên theo một hướng làm ta ngạc nhiên. Vì vậy, có khi bạn đã thuộc các công thức đúng mà vẫn tin một trong những quan niệm dưới đây. Mỗi khung nêu tên một quan niệm, nói vì sao nó sai và chỉ ra chỗ trong bài giải quyết nó.

::: misconception mis:l-needs-turning (Một vật phải quay thì mới có mômen động lượng)
"Vật trượt chuyển động trên một đường thẳng, nên nó không có mômen động lượng." Mômen động lượng đối với một điểm $O$ là $\mathbf{r}\times\mathbf{p}$, và một quỹ đạo thẳng không làm nó bằng không. Một vật trượt đi qua $O$ ở khoảng cách $d$ có $L = d\,p$, và giá trị này không đổi trên suốt đường thẳng (@fig:l-straight-line). Ở điểm gần $O$ nhất, một vật trượt trên đường thẳng và một vật trượt trên đường tròn bán kính $d$ có cùng mômen động lượng đối với $O$, như @fig:misconception-l-needs-motion cho thấy. Mối liên hệ này cũng sai theo chiều ngược lại. Một [con mèo đang rơi]{.idx key="mèo rơi"} lúc đầu không có mômen động lượng, vậy mà nó vẫn lật mình được. Nó thay đổi hình dạng, và mômen động lượng toàn phần của nó luôn bằng không (@fig:cat-righting). @sec:angular-momentum-of-a-particle cho định nghĩa.
:::

::: figure fig:misconception-l-needs-motion {fig=m1-09-misconception-l-needs-motion width=1}
Hai vật trượt cùng khối lượng và cùng tốc độ, ở thời điểm mỗi vật gần điểm $O$ nhất. (a) Một vật trượt trên một đường thẳng. (b) Vật kia chuyển động trên một đường tròn quanh $O$. Cả hai có cùng cánh tay đòn $d$, nên cả hai có $L = d\,p$ đối với $O$. Chỉ vật thứ hai quay quanh $O$.
:::

::: figure fig:cat-righting {fig=m1-09-cat-righting width=1}
Một con mèo rơi khi đang ngửa bụng lên trên lật mình lại với mômen động lượng bằng không, trong một sơ đồ gồm hai nửa thân. (a) Lúc đầu nó ngửa bụng lên trên. (b) Nó co chân trước lại và duỗi chân sau ra. Nửa trước quay được một góc lớn, và nửa sau quay một chút theo chiều ngược lại. (c) Sau đó nó duỗi chân trước ra và co chân sau lại, và nửa sau quay theo kịp. Ở mỗi thời điểm, hai phần có mômen động lượng bằng nhau và ngược chiều.
:::

::: misconception mis:l-same-every-point (Một vật chỉ có một mômen động lượng)
"Mômen động lượng của quả bóng là $\qty{5.5}{kg m^2/s}$." Câu này chưa đầy đủ cho đến khi nó nêu tên điểm. Trong @exr:l-two-points, cùng một quả bóng có $\qty{5.5}{kg m^2/s}$ đối với gốc tọa độ và $\qty{4.0}{kg m^2/s}$ đối với một điểm khác. Một vật có một động lượng, nhưng mômen động lượng của nó thay đổi theo điểm, giống như mômen lực. Chỉ một hệ có động lượng toàn phần bằng không mới có cùng mômen động lượng đối với mọi điểm. Định lí mômen động lượng đúng khi mômen lực và mômen động lượng được lấy đối với cùng một điểm. @sec:conservation-of-angular-momentum tách $\mathbf{L}$ thành phần quỹ đạo và phần riêng.
:::

::: misconception mis:gyroscope-defies-gravity (Con quay hồi chuyển triệt tiêu trọng lực)
"Chuyển động quay giữ bánh xe lên, nên sợi dây chịu ít trọng lượng hơn." Không phải vậy. Tâm của bánh xe đang tuế sai chuyển động trên một đường tròn nằm ngang, nên hợp lực theo phương thẳng đứng lên bánh xe bằng không, và sợi dây kéo lên với toàn bộ trọng lượng $Mg$. Một lực kế mắc trên sợi dây chỉ cùng một giá trị như khi bánh xe không quay và treo đứng yên. Chuyển động quay thay đổi tác dụng của mômen lực. Khi bánh xe không quay, mômen của trọng lượng làm bánh xe lật xuống, và nó đung đưa trên sợi dây. Khi bánh xe quay nhanh, cùng mômen lực đó làm vectơ $\mathbf{L}$ lớn quay sang ngang, và trục chuyển động trên một đường tròn nằm ngang. @sec:precession cho tốc độ tuế sai.
:::

::: misconception mis:skater-energy-conserved (Năng lượng của vận động viên trượt băng đang quay được bảo toàn)
"Không có mômen lực nào tác dụng lên vận động viên, nên không có gì trong chuyển động quay của cô thay đổi." Mômen động lượng của cô không đổi, nhưng động năng thì có. Với $L$ cố định, $K = L^2/(2I)$, nên $K$ tăng khi cô thu tay vào. Trong @ex:skater-energy, nó tăng từ $\qty{155}{J}$ lên $\qty{453}{J}$. Cơ bắp của cô thực hiện công này, vì bàn tay cô chuyển động vào trong trong khi kéo vào trong. Mômen ngoại lực bằng không giữ $\mathbf{L}$ không đổi, và nó không nói gì về công của nội lực. @sec:angular-momentum-and-energy bàn về năng lượng.
:::

::: misconception mis:coriolis-sink (Sự quay của Trái Đất quyết định chiều xoáy trong bồn rửa)
"Ở bắc bán cầu nước chảy xuống lỗ thóat theo chiều ngược kim đồng hồ, còn ở nam bán cầu theo chiều kim đồng hồ." Sự quay của Trái Đất đúng là đẩy nước đang chuyển động sang ngang, nhưng trong một [bồn rửa]{.idx} lực đẩy này quá yếu. Ở vĩ độ $\qty{45}{°}$, phần quay của Trái Đất quanh phương thẳng đứng vào khoảng $\qty{5e-5}{rad/s}$. Nước trong bồn giữ những dòng chảy nhỏ từ vòi trong nhiều phút, có thể cỡ $\qty{1}{mm/s}$ ở cách lỗ thóat $\qty{0.1}{m}$. Đó là một chuyển động quay $\qty{1e-2}{rad/s}$, lớn hơn hai trăm lần. Khi nước chảy vào lỗ thóat, mômen động lượng của nó gần như không đổi (@sec:conservation-of-angular-momentum), nên chuyển động quay nhỏ này lớn dần thành dòng xoáy. Cách bạn đổ nước vào bồn quyết định chiều xoáy. Trái Đất chỉ quyết định trong một bể rộng để yên suốt một ngày [@shapiro1962; @trefethen1965], và trong những cơn bão rộng hàng trăm kilômét. Chương 13 dẫn ra lực ngang này, lực Coriolis.
:::
