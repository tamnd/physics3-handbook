---
title: Dựng một hàm Green
source: content/F4-mathematical-methods-for-physics-ii/11-green/02-grn-construction.md
source_hash: "2a96195d"
translator: agent
reviewed_by: ""
---

Hình lều được ghép từ hai đường thẳng, mỗi đường bằng không ở một đinh, nối với nhau dưới túi bằng một góc gãy. Trong lập luận ấy không chỗ nào cần các đường phải thẳng. Mọi phương trình tuyến tính cấp hai có một điều kiện ở mỗi đầu đều có hai nghiệm khi không có tải: một nghiệm thỏa điều kiện bên trái và một nghiệm thỏa điều kiện bên phải. Nối chúng tại chỗ đặt tải với góc gãy đúng mức, ta được hàm Green của phương trình. Mục này biến điều đó thành một công thức, dùng nó cho một sợi dây kim loại được nung nóng và mất nhiệt ra không khí, và thấy rằng đáp ứng không đổi khi đổi chỗ tải với chỗ ta nhìn.

## Công thức

Viết phương trình dưới dạng của Chương 8, với tải $f(x)$:
$$ -\bigl(p(x)\,u'\bigr)' + q(x)\,u = f(x) , \qquad a < x < b , $$ {#eq:grn-general}
với một điều kiện tại $x = a$ và một điều kiện tại $x = b$, chẳng hạn $u = 0$ hoặc $u' = 0$. Sợi dây là trường hợp $p = F_\mathrm{T}$ và $q = 0$. Hàm Green $G(x, x')$ là nghiệm ứng với tải điểm đơn vị, $f = \delta(x - x')$, với cùng hai điều kiện ấy.

Ở xa $x'$ tải bằng không, nên ở mỗi bên $G$ là nghiệm của phương trình không có tải. Gọi $u_1$ là một nghiệm không tải thỏa điều kiện tại $a$, và $u_2$ là một nghiệm thỏa điều kiện tại $b$. Bên trái tải, $G$ phải là một bội của $u_1$, vì không có nghiệm nào khác thỏa điều kiện bên trái; bên phải tải, $G$ là một bội của $u_2$. Hai điều kiện xác định hai hệ số ấy. Thứ nhất, $G$ liên tục tại $x'$; nếu không, số hạng $(pu')'$ sẽ chứa đạo hàm của một bước nhảy, tức một hàm delta trong $u'$, mà tải không có phần nào như thế. Thứ hai, lấy tích phân @eq:grn-general trên một khoảng ngắn quanh $x'$. Số hạng $qu$ hữu hạn nên không đóng góp gì, còn tải cho $1$:
$$ p(x')\bigl[G'(x'^+) - G'(x'^-)\bigr] = -1 . $$ {#eq:grn-jump}
Đây chính là góc gãy của sợi dây, @eq:grn-kink, với lực căng được thay bằng $p$. Thử $G = c\,u_2(x')\,u_1(x)$ ở bên trái và $G = c\,u_1(x')\,u_2(x)$ ở bên phải. Tại $x = x'$ cả hai đều bằng $c\,u_1(x')\,u_2(x')$, nên $G$ liên tục với mọi $c$. Khi đó điều kiện bước nhảy cho $c = 1/C$, với
$$ G(x, x') = \frac{u_1(x_<)\,u_2(x_>)}{C} , \qquad C = p\,\bigl(u_1'u_2 - u_1u_2'\bigr) . $$ {#eq:grn-recipe}
Thoạt nhìn, số $C$ có vẻ phụ thuộc vào chỗ ta tính nó, nhưng thật ra không phải vậy. Đạo hàm của nó là $(pu_1')'u_2 - u_1(pu_2')'$, vì hai số hạng $pu_1'u_2'$ triệt tiêu nhau. Khi không có tải, cả hai nghiệm đều thỏa $(pu')' = qu$, nên đạo hàm ấy bằng $qu_1u_2 - u_1qu_2 = 0$. Vậy $C$ là một số duy nhất trên cả khoảng, và ta có thể tính nó ở chỗ nào dễ nhất (@fig:grn-recipe).

Công thức không dùng được khi $C = 0$. Khi đó $u_1$ và $u_2$ là cùng một nghiệm, chỉ sai khác một thừa số: một dáng tự do thỏa cả hai điều kiện ở hai đầu cùng lúc, và không tải điểm nào được đỡ. Một sợi dây mà hai đầu buộc vào hai vòng trượt trên hai cột nhẵn có dáng tự do $u = 1$: treo túi vào thì hai vòng cứ thế trượt xuống. Một sợi dây kim loại có hai đầu được bọc cách nhiệt và không mất nhiệt ra không khí có dáng tự do $\theta = 1$: bộ nung đưa nhiệt vào, không gì lấy nhiệt ra, nên không có trạng thái dừng nào.

::: figure fig:grn-recipe {fig=f4-11-recipe width=1}
Công thức @eq:grn-recipe cho sợi dây nung nóng của @ex:grn-wire, với $mL = 4{,}24$. (a) Nghiệm $u_1 = \sinh mx$, bằng không ở đầu trái, và nghiệm $u_2 = \sinh m(L - x)$, bằng không ở đầu phải, mỗi nghiệm được chia tỉ lệ để bằng $1$ ở đầu xa (nét đứt). (b) Hàm Green cho một tải tại $x' = L/3$: một bội của $u_1$ ở bên trái, một bội của $u_2$ ở bên phải, bằng nhau tại $x'$, và độ dốc giảm đột ngột một lượng $1/p$ ở đó (màu nhấn).
:::

Với sợi dây, công thức lại cho hình lều. Với $u_1 = x$ và $u_2 = L - x$, ta có $C = F_\mathrm{T}\bigl[(L - x) + x\bigr] = F_\mathrm{T}L$, như nhau tại mọi $x$. Vậy $G = x_<(L - x_>)/(F_\mathrm{T}L)$, tức là @eq:grn-string chia cho $F_\mathrm{T}$. Ở đây $G$ tính bằng mét trên niutơn, là độ võng ứng với mỗi niutơn tải.

## Một sợi dây mất nhiệt

Một sợi dây đồng được kẹp giữa hai khối đồng thau nặng cách nhau \qty{30}{cm}, hai khối này luôn ở nhiệt độ phòng. Một bộ nung nhỏ kẹp vào dây đưa \qty{0.20}{W} vào dây tại một điểm. Nhiệt truyền dọc dây về phía hai khối, và trên đường đi nó thoát qua bề mặt dây ra không khí đứng yên. Gọi $\theta(x)$ là độ chênh nhiệt độ của dây so với phòng. Ở trạng thái dừng, nhiệt đi vào một đoạn ngắn $\Delta x$ dọc theo dây, $kA\,\theta''\,\Delta x$, phải thoát ra qua bề mặt của đoạn ấy, $hP\,\theta\,\Delta x$, hoặc là do bộ nung cấp. Ở đây $k$ là hệ số dẫn nhiệt của đồng, $A$ là diện tích tiết diện, $P$ là chu vi tiết diện, và $h$ là nhiệt lượng mất đi trên mỗi đơn vị diện tích bề mặt ứng với mỗi kelvin cao hơn nhiệt độ phòng. Vậy
$$ -kA\,\theta'' + hP\,\theta = Q\,\delta(x - x') , \qquad \theta(0) = \theta(L) = 0 . $$ {#eq:grn-wire}
Đây là @eq:grn-general với $p = kA$ và $q = hP$. Khi không có tải, $\theta'' = m^2\theta$, với $m^2 = hP/(kA)$. Nghiệm bằng không ở khối bên trái là $u_1 = \sinh mx$, và nghiệm bằng không ở khối bên phải là $u_2 = \sinh m(L - x)$. Tại $x = 0$, nơi $u_1 = 0$ và $u_1' = m$, hằng số là $C = kA\,m\sinh mL$. Theo @eq:grn-recipe
$$ G(x, x') = \frac{\sinh mx_<\,\sinh m(L - x_>)}{kA\,m\sinh mL} , $$ {#eq:grn-wire-green}
tính bằng kelvin trên oát, và bộ nung làm dây nóng thêm $\theta = Q\,G(x, x')$.

Độ dài $1/m$ cho biết nhiệt đi được bao xa dọc dây trước khi không khí lấy mất phần lớn. Ở xa cả hai khối, hai hàm sin hyperbolic trở thành hàm mũ, và $G$ giảm đi $e$ lần sau mỗi đoạn dài $1/m$ tính từ bộ nung. Không có không khí thì $m = 0$, và @eq:grn-wire-green trở thành hình lều của sợi dây, với $kA$ thay cho $F_\mathrm{T}$: khi đó nhiệt độ giảm theo đường thẳng từ bộ nung về mỗi khối.

::: example ex:grn-wire (Một bộ nung trên sợi dây đồng)
Sợi dây có đường kính \qty{1.0}{mm}, $k = \qty{400}{W/(m K)}$, và không khí đứng yên lấy đi của nó khoảng $h = \qty{20}{W/(m^2 K)}$. Bộ nung \qty{0.20}{W} đặt ở chính giữa, cách mỗi khối \qty{15}{cm}. Dây ngay dưới bộ nung nóng lên bao nhiêu?

*Ước lượng.* Mỗi nửa sợi dây mang \qty{0.10}{W} đi khỏi bộ nung. Nếu không khí không lấy gì, nửa dây ấy cần độ dốc $\theta' = \qty{0.10}{W}/(kA)$, với $kA = \qty{400}{W/(m K)}\times\qty{7.85e-7}{m^2} = \qty{3.14e-4}{W m/K}$. Độ dốc đó là \qty{318}{K/m}, và trên \qty{15}{cm} nó làm chỗ bộ nung nóng hơn phòng \qty{48}{K}. Không khí lấy nhiệt suốt dọc đường, nên độ tăng thật nhỏ hơn.

*Lời giải.* Chu vi là $P = \pi\times\qty{1.0}{mm} = \qty{3.14e-3}{m}$, nên
$$ m^2 = \frac{hP}{kA} = \frac{\qty{20}{W/(m^2 K)}\times\qty{3.14e-3}{m}}{\qty{3.14e-4}{W m/K}} = \qty{200}{m^{-2}} , \qquad \frac{1}{m} = \qty{7.1}{cm} . $$
Khi đó $mL = 4{,}24$. Tại $x = x' = L/2$, @eq:grn-wire-green cho $G = \sinh^2(mL/2)/(kA\,m\sinh mL) = \tanh(mL/2)/(2kA\,m) = \qty{109}{K/W}$, và
$$ \theta = \qty{0.20}{W}\times\qty{109}{K/W} = \qty{21.9}{K} . $$

*Kiểm tra.* Hai khối cách bộ nung hai lần độ dài $1/m$. Trên một sợi dây dài vô tận, độ tăng sẽ là $Q/(2kA\,m) = \qty{22.5}{K}$, và hai khối kéo nó xuống một chút, theo thừa số $\tanh(mL/2) = 0{,}972$. Nhiệt lượng cũng cân đối. Độ dốc tại mỗi khối là $\theta'(0) = Q\,m\sinh(mL/2)/(kA\,m\sinh mL)$, nên hai khối lấy đi $2kA\,\theta'(0) = \qty{0.047}{W}$, còn không khí lấy nốt \qty{0.153}{W}.
:::

::: figure fig:grn-wire {fig=f4-11-wire width=1}
Sợi dây của @ex:grn-wire, dài \qty{30}{cm} giữa hai khối ở nhiệt độ phòng, với bộ nung \qty{0.20}{W}. (a) Độ tăng $\theta$ dọc dây khi bộ nung ở giữa (màu nhấn), \qty{21.9}{K} ngay dưới nó, và hai đường thẳng mà dây sẽ theo nếu không có không khí (nét đứt), \qty{47.7}{K} dưới bộ nung. (b) Độ tăng khi bộ nung ở \qty{5}{cm} (màu nhấn) và ở \qty{15}{cm} (nét đứt). Khi bộ nung ở \qty{5}{cm}, điểm tại \qty{15}{cm} nóng thêm \qty{4.08}{K}. Khi bộ nung ở \qty{15}{cm}, điểm tại \qty{5}{cm} cũng nóng thêm đúng \qty{4.08}{K} (các chấm).
:::

## Đổi chỗ tải và chỗ nhìn

Dời bộ nung tới $x' = \qty{5}{cm}$, gần khối bên trái. Dây ngay dưới nó nóng thêm \qty{17.0}{K}, còn điểm tại \qty{15}{cm} nóng thêm \qty{4.08}{K}. Bây giờ đặt bộ nung tại \qty{15}{cm} và đọc điểm tại \qty{5}{cm}. Điểm ấy lại nóng thêm \qty{4.08}{K}, đúng đến ba chữ số (@fig:grn-wire). Đó không phải là một sự trùng hợp của các con số. Trong @eq:grn-recipe, đổi chỗ $x$ và $x'$ thì $x_<$ và $x_>$ vẫn giữ nguyên, nên
$$ G(x, x') = G(x', x) . $$ {#eq:grn-reciprocity}
Đáp ứng tại $x$ đối với một tải tại $x'$ bằng đáp ứng tại $x'$ đối với cùng tải ấy đặt tại $x$. Đó là **tính thuận nghịch của đáp ứng**. Sợi dây cũng cho thấy điều này. Một túi ở một phần tư chiều dài kéo điểm giữa xuống \qty{12.3}{mm}, và cũng túi ấy đặt ở giữa kéo điểm một phần tư xuống \qty{12.3}{mm} (@fig:grn-reciprocity). Hai dáng dây khác nhau, vậy mà hai số đọc lại trùng nhau.

Tính đối xứng này cũng không phải là sự tình cờ của công thức. Nó đến từ dạng @eq:grn-general, dạng của Chương 8. Viết $\mathcal{L}u = -(pu')' + qu$ như ở chương đó, và xét các đáp ứng $G_1(x) = G(x, x_1)$ và $G_2(x) = G(x, x_2)$ ứng với tải đặt tại hai điểm, sao cho $\mathcal{L}G_1 = \delta(x - x_1)$ và $\mathcal{L}G_2 = \delta(x - x_2)$. Cả hai đều thỏa các điều kiện ở hai đầu của bài toán, nên các giá trị ở hai đầu trong đẳng thức Green @eq:stl-green triệt tiêu, và đẳng thức ấy cho $\int_a^b (G_2\,\mathcal{L}G_1 - G_1\,\mathcal{L}G_2)\,\mathrm{d}x = 0$. Mỗi hàm delta chọn ra một giá trị:
$$ \int_a^b \bigl[G_2\,\delta(x - x_1) - G_1\,\delta(x - x_2)\bigr]\,\mathrm{d}x = G(x_1, x_2) - G(x_2, x_1) = 0 . $$
Vậy mọi phương trình có dạng @eq:grn-general, với cùng một loại điều kiện cho cả hai hàm ở mỗi đầu, đều có hàm Green đối xứng. Theo ngôn ngữ của F3, Chương 11, $\mathcal{L}$ là một ma trận đối xứng và $G$ là ma trận nghịch đảo của nó, mà nghịch đảo của một ma trận đối xứng thì đối xứng. Năm 1864, Maxwell tìm ra quy tắc này cho các khung giàn cầu: một tải đặt tại một mắt giàn làm mắt thứ hai dịch chuyển đúng bằng lượng mà cùng tải ấy đặt tại mắt thứ hai làm mắt thứ nhất dịch chuyển [@maxwell1864]. Các kĩ sư dùng nó để đỡ công sức. Muốn biết một tải đặt ở chỗ bất kì trên dầm làm dầm uốn bao nhiêu tại một điểm B, họ không cần dời tải dọc dầm. Họ đặt một tải tại B và đo dáng của cả cái dầm.

Quy tắc đúng khi phương trình có sẵn dạng @eq:grn-general. Cho chính sợi dây chuyển động dọc theo chiều dài của nó với tốc độ $v$, như khi nó được kéo qua máy cán. Khi đó mỗi đoạn dây mang theo nhiệt của nó, và phương trình có thêm số hạng $\rho c A v\,\theta'$, trong đó $\rho c$ là nhiệt lượng cần để làm một mét khối đồng nóng thêm một kelvin. Mọi phương trình cấp hai vẫn đưa được về dạng của Chương 8: ở đây thừa số $\mu(x) = e^{-\rho c v x/k}$ biến $-kA\theta'' + \rho c A v\,\theta'$ thành $-(kA\mu\theta')'/\mu$. Nhưng thừa số ấy cũng nhân vào tải, và cái đối xứng là $G(x, x')/\mu(x')$ chứ không phải $G$. Khi đó một bộ nung ở phía trên dòng làm một điểm ở phía dưới dòng nóng hơn so với chiều ngược lại, theo thừa số $\mu(x')/\mu(x) = e^{\rho c v(x - x')/k}$.

::: figure fig:grn-reciprocity {fig=f4-11-reciprocity width=1}
Tính thuận nghịch trên sợi dây của @fig:grn-opening, với độ võng vẽ sâu gấp mười lần thực tế. (a) Một túi \qty{50}{g} tại điểm một phần tư A: dây võng \qty{18.4}{mm} tại A và \qty{12.3}{mm} tại điểm giữa B. (b) Cũng túi ấy tại B: dây võng \qty{24.5}{mm} tại B và cũng đúng \qty{12.3}{mm} tại A (các chấm màu nhấn).
:::

::: check chk:grn-construction
1. Dùng công thức @eq:grn-recipe với $u_1 = x$ và $u_2 = L - x$ cho phương trình $-u'' = f$, với $u = 0$ ở cả hai đầu. Tính $C$ tại $x = 0$ và tại $x = L$.
2. Trong @eq:grn-wire, $p$, $q$ và $G$ có đơn vị gì?
3. Bộ nung của @ex:grn-wire đặt tại \qty{5}{cm} làm điểm tại \qty{10}{cm} nóng thêm \qty{8.37}{K}. Cũng bộ nung ấy đặt tại \qty{10}{cm} làm điểm tại \qty{5}{cm} nóng thêm bao nhiêu?
:::
