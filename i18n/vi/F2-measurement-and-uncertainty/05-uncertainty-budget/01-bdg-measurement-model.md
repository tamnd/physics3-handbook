---
title: Mô hình đo
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/01-bdg-measurement-model.md
source_hash: "a50f88a0"
translator: agent
reviewed_by: ""
---

Một phép đo hiếm khi đọc trực tiếp đại lượng đo của nó. Một con lắc cho $g$ thông qua một chiều dài và một chu kì, và một thước dây cho một chiều dài thông qua một số đọc và trạng thái của thước. Quy tắc biến các đại lượng bạn biết thành đại lượng bạn muốn là **mô hình đo**. VIM định nghĩa nó là quan hệ toán học giữa mọi đại lượng đã biết là có tham gia vào một phép đo [@jcgm2012vim]. TCVN 6165:2009 cũng gọi nó là *mô hình đo*. Ở dạng tường minh thường gặp, nó là một hàm
$$ Y = f(X_1, X_2, \dots, X_N) . $$ {#eq:bdg-model}
Ở đây $Y$ là **đại lượng đầu ra**, đại lượng có giá trị đo được tính từ mô hình. Các $X_i$ là các **đại lượng đầu vào**: các đại lượng mà bạn đo, hoặc lấy giá trị theo cách khác, để tính $Y$. TCVN 6165:2009 gọi chúng là *đại lượng đầu ra trong mô hình đo* và *đại lượng đầu vào trong mô hình đo*. GUM viết các ước lượng của chúng bằng chữ thường, $x_i$, và ước lượng của đầu ra là $y = f(x_1, \dots, x_N)$ [@jcgm2008gum]. @fig:bdg-model-box vẽ mô hình thành một chiếc hộp.

::: figure fig:bdg-model-box {fig=f2-05-model-box width=0.9}
Một mô hình đo dưới dạng một chiếc hộp. (a) Dạng tổng quát: các đại lượng đầu vào $X_1$ đến $X_N$, mỗi đại lượng có một ước lượng và một độ bất định chuẩn, đi vào một chiếc hộp có nhãn $f$. Đại lượng đầu ra $Y$ đi ra khỏi hộp. (b) Mô hình của con lắc điện thoại, với đầu ra là $g$. Sáu đầu vào đi vào: chiều dài sợi chỉ $\ell$, khoảng cách $d$ đến khối tâm, chu kì $T$, biên độ $\theta_0$, bình phương bán kính quán tính $r_\mathrm{g}^2$ và hệ số không khí $C_\mathrm{b}$.
:::

## Các hiệu chính là đầu vào

Chương 2 hiệu chính một số đọc $r$ bằng một phép hiệu chuẩn, $y = r + C$, và giữ lại độ bất định của $C$ (@eq:ins-corrected). Đó là một mô hình có hai đầu vào. Mọi hiệu chính đều thuộc về mô hình theo cùng một cách, như một đầu vào có một ước lượng và một độ bất định chuẩn. Một hiệu chính cộng thường có ước lượng bằng không, và một hệ số hiệu chính có ước lượng bằng một. Một số hạng có ước lượng bằng không vẫn thuộc về mô hình, vì độ bất định của nó không biến mất theo. Một thước dây cấp II không có giấy chứng nhận có một sai số mà bạn không biết. Ước lượng tốt nhất của bạn cho hiệu chính của nó là không, nhưng sai số cho phép lớn nhất vẫn cho nó một độ bất định chuẩn.

::: example ex:bdg-table-model (Mô hình của chiều dài một chiếc bàn)
Chiếc bàn của @ex:msr-table-length có một cạnh sau đọc được $r = \qty{1506}{mm}$ trên một thước dây thép cấp II, đọc tới milimét gần nhất ở mỗi đầu. Căn phòng ở $\theta$ = 25 °C, biết trong phạm vi $\pm 2$ K, và thước đúng ở $\theta_\mathrm{ref}$ = 20 °C. Thép nở ra theo $\alpha = \qty{11.5e-6}{1/K}$. Viết mô hình của chiều dài $L$, và tìm ước lượng của nó.

*Ước lượng.* Một thước ấm thì dài hơn, nên các vạch của nó xa nhau hơn và nó đọc thiếu (@fig:bdg-table-model). Trên 1,5 m và 5 K, thép dài thêm khoảng $10^{-5} \times 1{,}5$ m, gần 0,1 mm.

*Mô hình.* Các vạch của thước cách nhau $1 + \alpha(\theta - \theta_\mathrm{ref})$ lần khoảng cách danh nghĩa, và thước có một sai số chưa biết $\delta_\mathrm{c}$ của cấp của nó. Vậy
$$ L = r \bigl[ 1 + \alpha(\theta - \theta_\mathrm{ref}) \bigr] + \delta_\mathrm{c} . $$
Các đầu vào là $r$, $\theta$ và $\delta_\mathrm{c}$, còn $\alpha$ và $\theta_\mathrm{ref}$ được coi là chính xác. Đầu ra là $L$.

*Các ước lượng.* Hiệu chính theo nhiệt độ là $r\alpha(\theta - \theta_\mathrm{ref}) = \qty{0.0866}{mm}$. Hiệu chính theo cấp có ước lượng $\delta_\mathrm{c} = 0$, với sai số cho phép lớn nhất $\pm 0{,}7$ mm ở 2 m (@sec:ins-calibration), nên $u(\delta_\mathrm{c}) = \qty{0.7}{mm}/\sqrt{3} = \qty{0.404}{mm}$. Số đọc có $u(r) = \qty{0.408}{mm}$ từ hai đầu của nó (@ex:ins-two-ends). Nhiệt độ có $u(\theta) = \qty{2}{K}/\sqrt{3} = \qty{1.15}{K}$. Vậy $L = \qty{1506.09}{mm}$.

*Kiểm tra.* Hiệu chính theo nhiệt độ là 0,09 mm, như đã ước lượng, và nó được biết tới $r\alpha u(\theta) = \qty{0.020}{mm}$. Với quy tắc của @sec:bdg-combining, các số này cho $u_\mathrm{c}(L) = \qty{0.575}{mm}$. Bỏ số hạng nhiệt độ làm $u_\mathrm{c}$ thay đổi chưa tới 0,001 mm, như @ex:msr-table-length đã thấy.
:::

::: figure fig:bdg-table-model {fig=f2-05-table-model width=1}
Mô hình của chiều dài một chiếc bàn (@ex:bdg-table-model). (a) Một cạnh bàn được đọc bằng cùng một thước dây thép ở 20 °C và ở 25 °C, không theo tỉ lệ: độ nở được vẽ lớn hơn khoảng một nghìn lần. Các vạch của thước ấm xa nhau hơn, nên đầu cạnh bàn rơi vào trước vạch thứ mười của thước. (b) Ba thành phần của $u_\mathrm{c}(L)$ tính bằng mm: số đọc $r$, 0,408; hiệu chính theo cấp $\delta_\mathrm{c}$, 0,404; nhiệt độ $\theta$, 0,020. Giá trị tổng hợp của chúng là 0,575 mm.
:::

## Mô hình của con lắc

Với các dao động nhỏ của một chất điểm trên một sợi chỉ nhẹ, $g = 4\pi^2 L/T^2$, với $L$ từ điểm treo đến khối tâm (@eq:msr-pendulum). Một chiếc điện thoại vi phạm ba điều kiện của công thức đó, và mỗi điều kiện bị vi phạm trở thành một hiệu chính trong mô hình:
$$ g = \frac{4\pi^2 L}{T^2} \left( 1 + \frac{r_\mathrm{g}^2}{L^2} \right) \left( 1 + \frac{\theta_0^2}{16} \right)^2 C_\mathrm{b} , \qquad L = \ell + d . $$ {#eq:bdg-pendulum-model}
@fig:bdg-pendulum cho thấy các đại lượng. Sợi chỉ có chiều dài $\ell$ đi từ điểm treo đến điểm nó giữ chiếc túi. Khoảng cách $d$ đi từ điểm đó xuống khối tâm của điện thoại. Ba thừa số là các hiệu chính:

- *Kích thước của điện thoại.* Một vật dao động quanh một điểm treo là một con lắc vật lí. Nếu nó quay khi dao động, chu kì của nó bằng chu kì của một chất điểm ở $L + r_\mathrm{g}^2/L$. Ở đây $r_\mathrm{g}$ là bán kính quán tính của nó đối với khối tâm. Với một tấm đồng chất có các cạnh $a$ và $b$ dao động trong mặt phẳng của chính nó, $r_\mathrm{g}^2 = (a^2 + b^2)/12$.
- *Biên độ.* Một dao động có biên độ $\theta_0$, tính bằng radian, có chu kì dài hơn chu kì của một dao động nhỏ khoảng một phần $\theta_0^2/16$.
- *Không khí.* Không khí đẩy điện thoại lên bằng trọng lượng của lượng không khí mà nó chiếm chỗ. Lực kéo về tâm nhỏ đi theo tỉ số khối lượng riêng $\rho_\mathrm{a}/\rho_\mathrm{p}$ của không khí và của điện thoại, nên $C_\mathrm{b} = 1 + \rho_\mathrm{a}/\rho_\mathrm{p}$.

Chương 12 suy ra ba thừa số này. Ở đây chúng được coi là đã cho, và mỗi thừa số nhận một ước lượng và một độ bất định, như mọi đầu vào khác.

::: figure fig:bdg-pendulum {fig=f2-05-pendulum width=0.9}
Các đại lượng của mô hình con lắc điện thoại. (a) Không theo tỉ lệ: sợi chỉ có chiều dài $\ell$ treo từ điểm treo đến đỉnh của chiếc túi. Khoảng cách $d$ đi từ đó đến khối tâm của điện thoại, đánh dấu bằng một dấu chữ thập, và $L = \ell + d$. Dao động có biên độ $\theta_0$. (b) Theo tỉ lệ: chiếc điện thoại, có các cạnh $a = \qty{160}{mm}$ và $b = \qty{75}{mm}$, quay quanh khối tâm của nó khi dao động. Đường tròn bán kính $r_\mathrm{g}$ quanh tâm đó đánh dấu bán kính quán tính của nó.
:::

Với một chiếc điện thoại 160 mm nhân 75 mm trên một con lắc có $L = \qty{0.8}{m}$, ba thừa số được tính như sau. Thừa số đầu là $1 + r_\mathrm{g}^2/L^2 = 1{,}00407$, thừa số thứ hai là $(1 + \theta_0^2/16)^2 = 1{,}00180$ với $\theta_0 = 0{,}120$ rad. Thừa số thứ ba là $C_\mathrm{b} = 1{,}00061$ với không khí $\qty{1.2}{kg/m^3}$ và một điện thoại $\qty{1980}{kg/m^3}$. Gộp lại, chúng làm $g$ tăng 0,65 phần trăm, hơn sáu lần mục tiêu của Chương 1, 1 phần 1000. Một mô hình thiếu chúng cho một giá trị sai, dù bạn bấm giờ cẩn thận đến đâu.

Một mô hình là một sự lựa chọn. Nó chứa mọi đại lượng làm kết quả thay đổi một phần đáng kể của độ bất định của nó, và không chứa gì khác. @eq:bdg-pendulum-model bỏ qua khối lượng của sợi chỉ, độ giãn của sợi chỉ và thủy triều. @sec:bdg-sources tìm các nguồn độ bất định và nói vì sao mỗi nguồn đó có thể nằm ngoài mô hình.

::: check chk:bdg-model
1. Gọi tên các đại lượng đầu vào và đại lượng đầu ra của mô hình trong @ex:bdg-table-model.
2. Vì sao hiệu chính theo cấp $\delta_\mathrm{c}$ vẫn nằm trong mô hình, dù ước lượng của nó bằng không?
3. Một chiếc điện thoại 150 mm nhân 70 mm treo với $L = \qty{0.75}{m}$. Tìm $r_\mathrm{g}^2$ của một tấm đồng chất và thừa số $1 + r_\mathrm{g}^2/L^2$.
:::
