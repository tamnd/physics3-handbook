---
title: Năng lượng và năng lượng nghỉ
source: content/R1-special-relativity/08-energy-and-momentum/02-emc-energy.md
source_hash: "ae5afb40"
translator: agent
reviewed_by: ""
---

@sec:emc-momentum đã tìm ra động lượng mà một va chạm bảo toàn trong mọi hệ quy chiếu. Năng lượng đi kèm với nó suy ra từ định luật thứ hai của Newton dưới dạng $\mathbf{F} = d\mathbf{p}/dt$. Công mà một lực thực hiện lên một vật bằng động năng mà vật nhận thêm.

## Động năng suy ra từ công

Một lực $F$ dọc $x$ tác dụng lên một vật xuất phát từ trạng thái đứng yên. Trong mỗi bước ngắn $dx$, lực thực hiện công $F\,dx$, và động năng $K$ tăng đúng chừng ấy.

::: derivation der:emc-kinetic (Động năng)
Viết lực dưới dạng $dp/dt$, và dùng $dx/dt = u$:

$$
dK = F\,dx = \frac{dp}{dt}\,dx = u\,dp .
$$

Cộng các bước từ trạng thái đứng yên đến tốc độ $u$. Quy tắc đạo hàm của tích cho $d(pu) = u\,dp + p\,du$, nên

$$
K = \int_0^p u\,dp = pu - \int_0^u p\,du .
$$

Thay $p = \gamma_u m u$ từ @eq:emc-momentum. Tích phân cuối là

$$
\int_0^u \frac{m u\,du}{\sqrt{1 - u^2/c^2}} = \left[ -mc^2 \sqrt{1 - u^2/c^2} \right]_0^u = mc^2 - \frac{mc^2}{\gamma_u} .
$$

Vậy $K = \gamma_u m u^2 + mc^2/\gamma_u - mc^2$. Trong số hạng giữa, viết $1/\gamma_u = \gamma_u(1 - u^2/c^2)$. Khi đó hai số hạng đầu cộng lại thành $\gamma_u m\,(u^2 + c^2 - u^2) = \gamma_u mc^2$, và

$$
K = (\gamma_u - 1)\,mc^2 .
$$ {#eq:emc-kinetic}
:::

Electron trong câu hỏi Dự đoán có $K = \qty{10}{MeV}$ và $mc^2 = \qty{0.51100}{MeV}$. Theo @eq:emc-kinetic, hệ số Lorentz của nó là $\gamma_u = 1 + 10/0{,}51100 = 20{,}570$. Tốc độ của nó là $u/c = \sqrt{1 - 1/\gamma_u^2} = 0{,}99882$, chậm hơn $c$ khoảng 354 km/s. Câu trả lời của Newton, $6{,}26c$, lớn gấp hơn sáu lần.

Ở tốc độ thấp, khai triển nhị thức cho $\gamma_u - 1 = \tfrac{1}{2}\beta_u^2 + \tfrac{3}{8}\beta_u^4 + \dots$, nên

$$
K = \tfrac{1}{2}mu^2 + \tfrac{3}{8}\,\frac{mu^4}{c^2} + \dots
$$ {#eq:emc-k-series}

Số hạng đầu là động năng của Newton. Số hạng thứ hai bằng $\tfrac{3}{4}\beta_u^2$ lần số hạng đầu. Với một viên đạn súng trường bay \qty{1000}{m/s}, $\beta_u = 3{,}34 \times 10^{-6}$ và $\tfrac{3}{4}\beta_u^2 = 8{,}3 \times 10^{-12}$, tức một phần $1{,}2 \times 10^{11}$. Ở $0{,}1c$, động năng thật lớn hơn của Newton 0,76%, ở $0{,}5c$ lớn hơn 24%, và ở $0{,}9c$ nó lớn gấp 3,2 lần. @fig:emc-curves vẽ động lượng và động năng theo tốc độ, với các đường của Newton vẽ nét đứt.

::: figure fig:emc-curves {fig=r1-08-curves width=1}
Động lượng và động năng của một vật theo tốc độ $\beta_u = u/c$ của nó. (a) Động lượng $p/mc = \beta_u\gamma_u$, nét liền, và $\beta_u$ của Newton, nét đứt. Ở $0{,}6c$ chúng bằng 0,75 và 0,6. (b) Động năng $K/mc^2 = \gamma_u - 1$, nét liền, và $\tfrac{1}{2}\beta_u^2$ của Newton, nét đứt. Ở $0{,}8c$ chúng bằng 0,67 và 0,32. Các đường liền tăng không giới hạn khi tốc độ tiến gần $c$, được chỉ bằng đường chấm chấm.
:::

## Năng lượng nghỉ

Động năng là năng lượng $\gamma_u mc^2$ trừ đi hằng số $mc^2$. Gọi đại lượng thứ nhất là năng lượng của vật:

$$
E = \gamma_u mc^2 = K + mc^2 .
$$ {#eq:emc-energy}

Năng lượng $E$ là phần thời gian của động lượng bốn chiều, nhân với $c$ (@eq:fvc-p-energy). Khi vật đứng yên, nó là năng lượng nghỉ $E_0 = mc^2$. Với một hạt, $mc^2$ có vẻ là một hằng số mà phép ghi sổ thêm vào và không thí nghiệm nào thấy được. Một va chạm thứ hai cho thấy nó không chỉ có thế.

::: derivation der:emc-sticky (Hai cục dính vào nhau)
Trong hệ quy chiếu $S$, hai cục giống nhau khối lượng $m$ chuyển động dọc $x$ với vận tốc $+u$ và $-u$. Chúng gặp nhau, dính vào nhau và tạo thành một cục đứng yên, khối lượng $M$.

Hãy nhìn cùng va chạm ấy từ một hệ quy chiếu $S'$ chuyển động với tốc độ $w$ dọc $y$. Trong $S'$, cục sau cùng chuyển động theo chiều $-y'$ với tốc độ $w$. Mỗi cục nhỏ cũng chuyển động theo chiều $-y'$ với tốc độ $w$, và đi ngang với vận tốc $\pm u/\gamma_w$. Đây là @eq:lrt-add-across với vai trò của $x$ và $y$ đổi cho nhau. Như trong @der:emc-momentum, hệ số Lorentz của mỗi cục nhỏ trong $S'$ là $\gamma_w\gamma_u$.

Động lượng theo $y'$ được bảo toàn trong $S'$. Trước va chạm nó bằng $-2\gamma_w\gamma_u m w$, và sau va chạm nó bằng $-\gamma_w M w$. Vậy

$$
M = 2\gamma_u m .
$$ {#eq:emc-sticky}
:::

Cục sau cùng có khối lượng lớn hơn tổng hai phần của nó. Nhân @eq:emc-sticky với $c^2$:

$$
Mc^2 = 2mc^2 + 2(\gamma_u - 1)\,mc^2 = 2mc^2 + K ,
$$

trong đó $K$ là động năng của hai cục trước khi chúng gặp nhau. Động năng không mất đi. Nó làm cục nóng lên, và cục ấm có khối lượng lớn hơn một lượng $K/c^2$.

Đây là **sự tương đương giữa khối lượng và năng lượng**: khối lượng của một vật bằng năng lượng nghỉ của nó chia cho $c^2$, $m = E_0/c^2$. Một vật đứng yên nhận năng lượng $\Delta E$, dưới dạng nhiệt, năng lượng của một lò xo bị kéo giãn hay năng lượng của một liên kết hoá học, thì có thêm khối lượng $\Delta E/c^2$. Một vật phát ra năng lượng thì mất khối lượng. Einstein tìm ra điều này năm 1905 từ một vật phát ra ánh sáng [@einstein1905e]. Một hạt nhân bắt một neutron thì phát ra tia gamma. Khối lượng của nó giảm đúng bằng năng lượng của các tia ấy chia cho $c^2$, với sai lệch cỡ 4 phần 10 triệu [@rainville2005].

Đại lượng $m$ trong động lượng, năng lượng và động lượng bốn chiều là khối lượng trong hệ quy chiếu mà vật đứng yên. Mọi hệ quy chiếu đều đồng ý về nó, vì nó bằng chuẩn của động lượng bốn chiều chia cho $c$ (@eq:fvc-p-norm). Con số này là **khối lượng bất biến của hạt**. Một số sách cũ gọi $\gamma_u m$ là "khối lượng tương đối tính", đại lượng tăng theo tốc độ. Sách này không dùng tên ấy, vì $\gamma_u m$ là năng lượng chia cho $c^2$ và không cần một tên thứ hai [@okun1989].

::: example ex:emc-sun (Mặt Trời nhẹ dần)
Mặt Trời phát ra $\qty{3.828e26}{W}$. Mỗi giây và mỗi năm nó mất bao nhiêu khối lượng? Trong 4,57 tỉ năm nó đã mất bao nhiêu, nếu nó luôn sáng như ngày nay?

*Lời giải.* Mỗi giây Mặt Trời mất khối lượng $\qty{3.828e26}{J}/c^2 = \qty{3.828e26}{J}/(\qty{8.988e16}{m^2/s^2}) = \qty{4.259e9}{kg}$. Một năm có $\qty{3.156e7}{s}$, nên trong một năm nó mất $\qty{1.344e17}{kg}$. Trong 4,57 tỉ năm, con số này là $\qty{6.14e26}{kg}$. Trái Đất có khối lượng $\qty{5.97e24}{kg}$, nên Mặt Trời đã mất 103 lần khối lượng Trái Đất. Đó là $3{,}1 \times 10^{-4}$ khối lượng của Mặt Trời, $\qty{1.99e30}{kg}$.

*Kiểm tra.* Mặt Trời thuở trẻ mờ hơn ngày nay, nên lượng mất thật sự ít hơn một chút. Gió Mặt Trời mang đi thêm một lượng khối lượng cỡ một phần ba chừng ấy. Không điều nào làm thay đổi kết luận: Mặt Trời đã đốt chưa tới một phần nghìn khối lượng của nó.
:::

::: example ex:emc-battery (Một chiếc điện thoại được sạc)
Pin điện thoại chứa \qty{5000}{mAh} ở \qty{3.85}{V}. Khối lượng của nó tăng bao nhiêu khi được sạc từ cạn đến đầy?

*Lời giải.* Năng lượng là $\qty{5}{Ah} \times \qty{3.85}{V} = \qty{19.25}{Wh}$. Một oát giờ bằng \qty{3600}{J}, nên năng lượng là $\qty{69300}{J}$. Khối lượng tăng thêm là $\qty{69300}{J}/c^2 = \qty{7.7e-13}{kg}$, chưa tới một nanogam.

*Kiểm tra.* Pin có khối lượng khoảng \qty{70}{g}. Phần tăng thêm bằng một phần $9 \times 10^{10}$ khối lượng ấy, nhỏ hơn rất xa mức mà mọi cái cân có thể đo. Một phản ứng hoá học làm khối lượng thay đổi theo cùng quy tắc với một phản ứng hạt nhân, nhưng theo một tỉ lệ nhỏ hơn cả triệu lần.
:::

::: check chk:emc-energy
1. Tìm động năng của một electron ở $0{,}8c$ theo MeV, và giá trị mà Newton sẽ cho.
2. Ở tốc độ nào thì động năng của một vật bằng năng lượng nghỉ của nó?
3. Một lò xo đồ chơi bị nén và tích trữ \qty{1}{J}. Khối lượng của nó tăng bao nhiêu?
4. Một tách trà nóng có nặng hơn chính tách ấy khi đã nguội không?
:::
