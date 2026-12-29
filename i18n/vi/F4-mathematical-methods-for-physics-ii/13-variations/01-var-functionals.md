---
title: Mỗi đường đi một con số
source: content/F4-mathematical-methods-for-physics-ii/13-variations/01-var-functionals.md
source_hash: "ae1a553f"
translator: agent
reviewed_by: ""
---

Bản đồ trên điện thoại gán cho mỗi lộ trình giữa hai nơi một thời gian, rồi chọn lộ trình có thời gian nhỏ nhất. Thời gian ấy thuộc về cả lộ trình, không thuộc về riêng điểm nào trên đó. Cuộc đua ở đầu chương đặt cùng loại câu hỏi cho các máng. Mục này viết những con số như vậy thành tích phân dọc theo đường đi và tính thời gian trên máng thẳng. Sau đó nó thử một họ máng cong, và nói rõ thế nào là đường đi tốt nhất.

## Mỗi đường đi một con số

Mô tả máng bằng độ sâu $y(x)$ dưới điểm xuất phát, tại khoảng cách $x$ theo phương ngang. Máng ở đầu chương chạy từ $x = 0$ đến $x = \qty{2.0}{m}$, hai đầu cố định tại $y(0) = 0$ và $y(\qty{2.0}{m}) = \qty{1.0}{m}$. Một quy tắc gán cho mỗi hàm $y(x)$ một con số gọi là *phiếm hàm*. Ta viết nó với ngoặc vuông, $J[y]$, để nhắc rằng cả hàm số được đưa vào. Phần lớn các phiếm hàm trong vật lí là tích phân dạng

$$ J[y] = \int_{x_1}^{x_2} F(x, y, y')\,\mathrm{d}x , $$ {#eq:var-functional}

trong đó $F$ là một hàm thông thường của ba số: vị trí $x$, giá trị $y$ và độ dốc $y'$ tại đó.

Độ dài của đường cong là ví dụ đầu tiên. Một đoạn ngắn của nó có $\mathrm{d}s = \sqrt{\mathrm{d}x^2 + \mathrm{d}y^2} = \sqrt{1 + y'^2}\,\mathrm{d}x$, nên

$$ L[y] = \int_{x_1}^{x_2} \sqrt{1 + y'^2}\,\mathrm{d}x . $$ {#eq:var-length}

Sợi xích là ví dụ thứ hai. Gọi $z(x)$ là độ cao của nó và $\mu$ là khối lượng trên một đơn vị dài. Đoạn $\mathrm{d}s$ có khối lượng $\mu\,\mathrm{d}s$ ở độ cao $z$, và cả sợi xích có năng lượng

$$ U[z] = \mu g\int_{x_1}^{x_2} z\sqrt{1 + z'^2}\,\mathrm{d}x . $$ {#eq:var-chain-energy}

Sợi xích treo theo hình dạng làm năng lượng này nhỏ nhất với độ dài đã cho, và @sec:var-constraints sẽ tìm hình dạng ấy.

## Thời gian đi của hạt

Hạt trượt không ma sát, không vận tốc đầu, từ điểm xuất phát. Khi nó đã xuống sâu $y$, năng lượng cho $\tfrac12 mv^2 = mgy$, nên tốc độ là $v = \sqrt{2gy}$, bất kể hình dạng đoạn máng phía trên. Nó đi hết đoạn $\mathrm{d}s$ trong thời gian $\mathrm{d}s/v$ (@fig:var-element). Thời gian trên cả máng là

$$ T[y] = \int_0^{X} \sqrt{\frac{1 + y'^2}{2gy}}\,\mathrm{d}x . $$ {#eq:var-time}

Hàm dưới dấu tích phân trở nên vô hạn tại điểm xuất phát, nơi $y = 0$ và hạt chưa có tốc độ. Tích phân vẫn hữu hạn, vì hạt rời điểm xuất phát ngay. Gần điểm xuất phát, $y$ tăng tỉ lệ với $x$ hoặc nhanh hơn, và $\int x^{-1/2}\,\mathrm{d}x$ hữu hạn tại $x = 0$.

::: figure fig:var-element {fig=f4-13-element width=0.7}
Máng được mô tả bằng độ sâu $y(x)$ dưới điểm xuất phát, từ $x = 0$ đến $x = X$. Ở độ sâu $y$, hạt có tốc độ $v = \sqrt{2gy}$, và nó đi hết đoạn ngắn $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$ trong thời gian $\mathrm{d}s/v$.
:::

::: example ex:var-straight (Thời gian trên máng thẳng)
*Bài toán.* Một máng thẳng hạ \qty{1.0}{m} trên \qty{2.0}{m} theo phương ngang. Dùng @eq:var-time để tìm thời gian của hạt thả không vận tốc đầu.

*Ước lượng.* Cuối máng, hạt có tốc độ $\sqrt{2gy} = \qty{4.43}{m/s}$. Trên máng thẳng, tốc độ tăng đều, nên tốc độ trung bình bằng một nửa giá trị ấy. Vậy hạt đi hết \qty{2.24}{m} máng trong khoảng $2{,}24/2{,}21 = \qty{1.0}{s}$.

*Lời giải.* Máng là $y = x/2$, với $y' = 0{,}5$ ở mọi nơi, nên $1 + y'^2 = 1{,}25$. Khi đó

$$ T = \int_0^{2.0} \sqrt{\frac{1.25}{2g\,(x/2)}}\,\mathrm{d}x = \sqrt{\frac{1.25}{g}}\int_0^{2.0} x^{-1/2}\,\mathrm{d}x = \sqrt{\frac{1.25}{g}}\times 2\sqrt{2.0} = \qty{1.01}{s} . $$

*Kiểm tra.* Dọc theo máng, hạt có gia tốc không đổi $g\sin\theta = \qty{9.81}{m/s^2}/\sqrt 5 = \qty{4.39}{m/s^2}$. Nó đi hết $\qty{2.24}{m} = \tfrac12 at^2$ trong $t = \sqrt{2\times 2{,}24/4{,}39} = \qty{1.01}{s}$, trùng với kết quả trên. Trong căn của lời giải, $\unit{m}/(\unit{m/s^2})$ là $\unit{s^2}$, đúng như phải thế.
:::

## Thử một họ máng

Muốn thắng máng thẳng, hãy cho máng võng xuống dưới nó. Xét họ

$$ y_a(x) = \frac{x}{2} + a\,x\,(2 - x) , $$ {#eq:var-family}

với $x$ và $y$ tính bằng mét. Mọi thành viên đều đi qua đúng hai đầu, và ở giữa nằm dưới máng thẳng một khoảng $a$. Với $a = 0$ ta được máng thẳng. Thay $y_a$ vào @eq:var-time, đổi biến $x = u^2$ để bỏ chỗ vô hạn ở điểm xuất phát, rồi để máy tính lo phần tích phân. Thời gian giảm từ \qty{1.01}{s} tại $a = 0$ xuống \qty{0.862}{s} tại $a = 0{,}25$ và \qty{0.830}{s} tại $a = 0{,}5$. Sau đó nó tăng trở lại, lên \qty{0.881}{s} tại $a = 1{,}0$ (@fig:var-trials). Máng võng quá sâu cho hạt tụt nhanh, nhưng quãng đường lại quá dài: \qty{3.07}{m} so với \qty{2.24}{m} của máng thẳng.

::: figure fig:var-trials {fig=f4-13-trials width=1}
Họ máng của @eq:var-family. (a) Bốn máng, $a = 0$, $0{,}25$, $0{,}5$ và $1{,}0$. (b) Thời gian của hạt theo $a$, tính bằng giây, có đánh dấu bốn máng. Thời gian nhỏ nhất, \qty{0.830}{s}, tại $a = 0{,}52$, nơi độ dốc của đồ thị bằng không. Đường nét đứt là thời gian trên đường cycloid của @sec:var-brachistochrone, \qty{0.806}{s}, thấp hơn mọi thành viên của họ.
:::

Thời gian $T(a)$ là một hàm thông thường của một số, và nó nhỏ nhất tại nơi $\mathrm{d}T/\mathrm{d}a = 0$. Đó là $a = 0{,}52$, với thời gian \qty{0.830}{s}. Nhưng họ này chỉ chứa một kiểu đường cong. Thành viên tốt nhất của họ chỉ tốt nhất trong số những đường cong ấy. Một đường cong có hình dạng khác có thể còn tốt hơn. Đường cycloid của @sec:var-brachistochrone, tức đường cong ở đầu chương, mất \qty{0.806}{s}. Muốn tìm đường cong tốt nhất trong tất cả, ta phải cho mọi đường cong cùng thi.

## Đường đi dừng

Có một cách chung để cho mọi đường cong cùng thi. Xuất phát từ một đường đi bất kì $y(x)$, và chọn một thay đổi $\eta(x)$ bằng không ở cả hai đầu, để mọi đường đi đã đổi vẫn nối đúng hai điểm ấy. Các đường đi $y + \varepsilon\eta$ cho các con số

$$ J(\varepsilon) = J[y + \varepsilon\eta] , $$ {#eq:var-j-eps}

một hàm thông thường của một số $\varepsilon$. Với $\eta$ cố định, đây là một họ giống họ ở trên, và $y$ là thành viên ứng với $\varepsilon = 0$.

Đường đi $y$ có $\mathrm{d}J/\mathrm{d}\varepsilon = 0$ tại $\varepsilon = 0$, với mọi thay đổi $\eta$ bằng không ở hai đầu, gọi là một **đường đi dừng** của phiếm hàm $J$.

Trên đường đi dừng, một thay đổi nhỏ cỡ $\varepsilon$ chỉ làm $J$ đổi một lượng cỡ $\varepsilon^2$. Đường đi có $J$ nhỏ nhất là đường đi dừng, vì nếu có độ dốc theo hướng nào thì $J$ sẽ giảm về một phía. Đường đi có $J$ lớn nhất cũng dừng, và yên ngựa cũng vậy: ở đó có thay đổi làm $J$ tăng, có thay đổi làm $J$ giảm. Parabol tốt nhất của @fig:var-trials dừng đối với thay đổi duy nhất $\eta = x(2 - x)$ mà họ cho phép. Nó không phải đường đi dừng, vì những thay đổi khác, hướng về đường cycloid, vẫn làm thời gian giảm ở bậc nhất.

Mỗi phiếm hàm có các đường đi dừng riêng. Với độ dài @eq:var-length, máng thẳng là máng ngắn nhất, \qty{2.24}{m}. Với thời gian @eq:var-time, nó lại chậm nhất trong các máng đã thử. Đường ngắn nhất và đường nhanh nhất trả lời hai câu hỏi khác nhau, và không nhất thiết là cùng một đường cong.

::: check chk:var-functionals
1. Một đường cong cho trong tọa độ cực dưới dạng $r(\theta)$. Dùng $\mathrm{d}s^2 = \mathrm{d}r^2 + r^2\,\mathrm{d}\theta^2$ để viết độ dài của nó thành một phiếm hàm.
2. Một máng thẳng hạ $h$ trên khoảng cách $X$ theo phương ngang. Dùng @eq:var-time để chứng tỏ rằng hạt thả không vận tốc đầu mất $T = \sqrt{2(X^2 + h^2)/(gh)}$.
3. Vì sao thay đổi $\eta$ phải bằng không ở cả hai đầu? Hãy nói một thay đổi làm dịch điểm cuối có nghĩa gì với cuộc đua.
:::
