---
title: Chạy nhanh
source: content/B1-physics-of-everyday-things/02-running-and-jumping/03-jmp-running.md
source_hash: "749066b0"
translator: agent
reviewed_by: ""
---

Một vận động viên chạy nước rút ở tốc độ cao nhất đi được mười mét hoặc hơn trong mỗi giây. Điều gì quyết định tốc độ này? Phần lớn mọi người đoán trước hết rằng người chạy nhanh đảo chân nhanh hơn. Trong mục này chúng ta thấy rằng các phép đo nói một điều khác: người chạy nhanh đạp xuống mặt đất mạnh hơn, trong một lần tiếp xúc ngắn hơn. Chúng ta dựng một mô hình của một bước chạy từ xung lượng của @sec:jmp-standing-jump, và dùng nó để ước lượng lực dưới bàn chân của Usain Bolt.

## Một bước chạy

Chạy là một chuỗi những cú nhảy từ chân này sang chân kia. Mỗi bước có hai phần. Trong pha tiếp xúc, một bàn chân ở trên mặt đất trong thời gian tiếp xúc $t_\mathrm{c}$. Trong pha bay, không bàn chân nào chạm đất, trong thời gian trên không $t_\mathrm{a}$. Sau đó bàn chân kia tiếp đất, và bước tiếp theo bắt đầu. Độ dài bước $L_\mathrm{s}$ là quãng đường mà cơ thể đi được trong một bước, và tần số bước $f_\mathrm{s}$ là số bước trong mỗi giây. Ở một tốc độ đều $v$,
$$ f_\mathrm{s} = \frac{1}{t_\mathrm{c} + t_\mathrm{a}} , \qquad v = L_\mathrm{s} f_\mathrm{s} . $$ {#eq:jmp-step}
Một người chạy có thể đi nhanh hơn với những bước dài hơn, với nhiều bước hơn trong mỗi giây, hoặc với cả hai. Phương trình không cho biết cách nào. Để biết điều đó, chúng ta cần đến các lực.

@fig:jmp-stride-forces cho thấy các lực tác dụng lên một người chạy ở năm thời điểm của một bước. Trong pha bay chỉ có trọng lượng $W = mg$ tác dụng, và khối tâm chuyển động trên một parabol, như trong @mod:projectile. Trong pha tiếp xúc, mặt đất cũng đẩy lên bàn chân. Lúc chạm đất, bàn chân đặt xuống phía trước hông, và lực của mặt đất hướng lên và ra sau: nó hãm người chạy. Gần giữa pha tiếp xúc, bàn chân ở ngay dưới hông, và lực hướng thẳng lên và lớn nhất. Ở cuối pha tiếp xúc, bàn chân ở sau hông, và lực hướng lên và ra trước.

::: figure fig:jmp-stride-forces {fig=b1-02-stride-forces width=1}
Các lực tác dụng lên một người chạy ở năm thời điểm của một bước, theo mô hình lò xo khối lượng của @sec:jmp-legs-as-springs, một mô hình chứ không phải một phép đo: một cơ thể $\qty{70}{kg}$ trên một chân lò xo ở $\qty{5}{m/s}$. Mũi tên $F$ dọc theo chân là lực của mặt đất lên cơ thể, và $W$ là trọng lượng, vẽ theo cùng một tỉ lệ. Mặt đất hãm cơ thể trong nửa đầu của pha tiếp xúc và đẩy nó về phía trước trong nửa sau. Trong pha bay chỉ có trọng lượng tác dụng. Năm hình vẽ được đặt cạnh nhau, không ở đúng vị trí của chúng dọc theo đường chạy.
:::

Ở một tốc độ đều, lực hãm và lực đẩy về phía trước triệt tiêu nhau trong một bước, trừ một lực đẩy nhỏ bù cho lực cản của không khí. Lực về phía trước quan trọng nhất ở đầu cuộc chạy, khi người chạy tăng tốc; M1 đã mô hình hoá nó bằng @mod:sprinter. Ở tốc độ cao nhất, lực lớn là lực thẳng đứng, lực giữ cho người chạy không chạm đất. Mục này nói về lực đó.

## Lực của một bước

::: derivation der:jmp-step-force (Lực trung bình trong pha tiếp xúc)
Xét một bước của một người chạy ở tốc độ đều trên mặt đất nằm ngang, từ một lần chạm đất tới lần tiếp theo. Ở đầu và ở cuối bước, khối tâm ở cùng một độ cao và có cùng vận tốc thẳng đứng. Vì vậy động lượng theo phương thẳng đứng không thay đổi trong bước, và theo @eq:impulse-momentum, xung lượng thẳng đứng của mọi lực tác dụng lên người chạy bằng không. Trọng lượng tác dụng trong cả bước, thời gian $t_\mathrm{c} + t_\mathrm{a}$. Lực thẳng đứng của mặt đất $F_\mathrm{N}$ chỉ tác dụng trong pha tiếp xúc. Gọi $\bar F_\mathrm{c}$ là giá trị trung bình của $F_\mathrm{N}$ trong pha tiếp xúc. Khi đó
$$ \bar F_\mathrm{c}\, t_\mathrm{c} - W (t_\mathrm{c} + t_\mathrm{a}) = 0 , $$
nên
$$ \frac{\bar F_\mathrm{c}}{W} = 1 + \frac{t_\mathrm{a}}{t_\mathrm{c}} . $$ {#eq:jmp-step-force}
:::

Kết quả đúng với một cuộc chạy đều trên mặt đất nằm ngang, trong đó mỗi bước giống bước trước. Nó không nói gì về các cơ, nên nó đúng với một người chạy bộ, với một vận động viên chạy nước rút và với một con chuột túi đang nhảy. Trong pha tiếp xúc ngắn, mặt đất phải cung cấp toàn bộ xung lượng hướng lên mà trọng lượng lấy đi trong cả bước. Một người chạy ở trên không lâu gấp đôi thời gian ở trên mặt đất cần một lực trung bình bằng ba lần trọng lượng trong pha tiếp xúc.

Weyand và các cộng sự đã đo lực thẳng đứng của bảy vận động viên ở tốc độ cao nhất của họ, trên một máy chạy bộ có một bàn đo lực dưới băng chạy [@weyand2010]. Lực trung bình trong pha tiếp xúc là $2{,}08\,W$, và thời gian tiếp xúc là $\qty{0.108}{s}$. Theo @eq:jmp-step-force, $t_\mathrm{a}/t_\mathrm{c} = 2{,}08 - 1 = 1{,}08$, nên
$$ t_\mathrm{a} = 1.08 \times \qty{0.108}{s} = \qty{0.117}{s} . $$
Các vận động viên này ở trên không lâu hơn một nửa của mỗi bước một chút.

Lực trong pha tiếp xúc không phải là hằng số. Nó tăng từ không lúc chạm đất lên một đỉnh rồi giảm về không lúc rời đất. Một nửa hình sin là một mô hình đơn giản của dạng này, và @sec:jmp-legs-as-springs cho thấy nó đến từ đâu. Giá trị trung bình của một nửa hình sin bằng $2/\pi$ giá trị đỉnh của nó, nên đỉnh bằng $\pi/2 = 1{,}571$ lần giá trị trung bình. Với giá trị trung bình $2{,}08\,W$, điều này cho đỉnh $3{,}27\,W$. Đỉnh đo được là $3{,}62\,W$ [@weyand2010], nên lực thật nhọn hơn một nửa hình sin. Mô hình cho độ lớn của đỉnh với sai lệch khoảng 10 phần trăm.

## Những cái chân vung trong cùng một thời gian

Thời gian vung $t_\mathrm{sw}$ của một chân là thời gian từ lúc mũi chân của nó rời đất tới lần chạm đất tiếp theo của nó. Trong khi chân này vung về phía trước trong không khí, cơ thể bay, bàn chân kia thực hiện lần tiếp xúc của nó, và cơ thể lại bay. Vì vậy
$$ t_\mathrm{sw} = t_\mathrm{c} + 2 t_\mathrm{a} . $$ {#eq:jmp-swing}
Với các vận động viên của Weyand và các cộng sự, $t_\mathrm{sw} = \qty{0.108}{s} + 2 \times \qty{0.117}{s} = \qty{0.341}{s}$.

Trong một nghiên cứu trước đó, Weyand và các cộng sự đã so sánh 33 người chạy có tốc độ cao nhất từ $\qty{6.2}{m/s}$ tới $\qty{11.1}{m/s}$ [@weyand2000]. Ở tốc độ cao nhất của mỗi người chạy, họ đo thời gian vung và lực thẳng đứng trung bình trong pha tiếp xúc. Thời gian vung không thay đổi theo tốc độ cao nhất. Lực thì có: đường khớp của họ cho lực trung bình trên trọng lượng lớn hơn 1,26 lần ở một người chạy có tốc độ cao nhất $\qty{11.1}{m/s}$ so với một người có $\qty{6.2}{m/s}$ [@weyand2000]. Người chạy nhanh không vung chân về phía trước nhanh hơn người chạy chậm. Họ đạp xuống mạnh hơn.

::: model mod:jmp-runner (Người chạy ở tốc độ cao nhất)
Một người chạy có trọng lượng $W$ chạy với một tốc độ cao nhất đều $v$ trên mặt đất nằm ngang. Mô hình giả thiết rằng:

- mọi bước đều như nhau, nên @eq:jmp-step-force đúng;
- trong khi bàn chân ở trên mặt đất, cơ thể đi được một độ dài tiếp xúc cố định $L_\mathrm{c}$, cỡ chiều dài của chân, nên $t_\mathrm{c} = L_\mathrm{c}/v$;
- thời gian vung $t_\mathrm{sw}$ như nhau với mọi người chạy ở mọi tốc độ, nên $t_\mathrm{a} = (t_\mathrm{sw} - t_\mathrm{c})/2$ theo @eq:jmp-swing;
- hai chân thực hiện cùng một công.

Chúng ta lấy các giá trị mô hình $t_\mathrm{sw} = \qty{0.34}{s}$, từ các phép đo ở trên, và $L_\mathrm{c} = \qty{1.0}{m}$.
:::

Đưa $t_\mathrm{c}$ và $t_\mathrm{a}$ của mô hình vào @eq:jmp-step-force:
$$ \frac{\bar F_\mathrm{c}}{W} = 1 + \frac{t_\mathrm{sw} - t_\mathrm{c}}{2 t_\mathrm{c}} = \frac{t_\mathrm{sw} + t_\mathrm{c}}{2 t_\mathrm{c}} = \frac{v\, t_\mathrm{sw} + L_\mathrm{c}}{2 L_\mathrm{c}} . $$
Giải ra tốc độ:
$$ v = \frac{L_\mathrm{c}}{t_\mathrm{sw}} \left( \frac{2 \bar F_\mathrm{c}}{W} - 1 \right) . $$ {#eq:jmp-top-speed}
Trong mô hình, tốc độ cao nhất tăng theo một đường thẳng với lực trung bình trên trọng lượng. Một người chạy nhanh hơn có pha tiếp xúc ngắn hơn, nhưng chân cần cùng một thời gian để vung, nên cơ thể phải bay lâu hơn. Chỉ một lực lớn hơn trong pha tiếp xúc ngắn hơn mới cho pha bay dài hơn. Độ dài bước suy ra từ @eq:jmp-step và @eq:jmp-step-force:
$$ L_\mathrm{s} = v (t_\mathrm{c} + t_\mathrm{a}) = v\, t_\mathrm{c} \left(1 + \frac{t_\mathrm{a}}{t_\mathrm{c}}\right) = \frac{\bar F_\mathrm{c}}{W}\, L_\mathrm{c} . $$ {#eq:jmp-step-length}
Một người chạy đạp với lực trung bình $2\,W$ đi được hai độ dài tiếp xúc trong mỗi bước: một trên mặt đất và một trên không.

@fig:jmp-grf-speeds cho thấy lực của người chạy mô hình trong một bước ở ba tốc độ cao nhất. Ở $\qty{6.2}{m/s}$, pha tiếp xúc kéo dài $\qty{0.161}{s}$ và pha bay $\qty{0.089}{s}$, và lực trung bình là $1{,}55\,W$. Ở $\qty{11.1}{m/s}$, pha tiếp xúc kéo dài $\qty{0.090}{s}$ và pha bay $\qty{0.125}{s}$, và lực trung bình là $2{,}39\,W$. Người chạy nhanh hơn ở trên mặt đất trong thời gian ngắn hơn và ở trên không trong thời gian dài hơn.

::: figure fig:jmp-grf-speeds {fig=b1-02-grf-speeds width=0.9}
Lực thẳng đứng của mặt đất trên trọng lượng trong một bước của người chạy mô hình của @mod:jmp-runner, với $L_\mathrm{c} = \qty{1.0}{m}$ và $t_\mathrm{sw} = \qty{0.34}{s}$, ở ba tốc độ cao nhất; một mô hình, không phải một phép đo. Mỗi pha tiếp xúc là một nửa hình sin có lực trung bình của @eq:jmp-step-force, và dấu chấm đánh dấu cuối bước. Đường nét đứt là trọng lượng. Ở $\qty{11.1}{m/s}$, pha tiếp xúc ngắn hơn và đỉnh cao hơn so với ở $\qty{6.2}{m/s}$.
:::

Mô hình cho lực trung bình ở $\qty{11.1}{m/s}$ lớn hơn 1,54 lần so với ở $\qty{6.2}{m/s}$, nhưng tỉ số đo được là 1,26. Hai giá trị khác nhau 22 phần trăm. Mô hình lấy cùng một độ dài tiếp xúc ở mọi tốc độ, còn độ dài tiếp xúc của người chạy thật thay đổi theo tốc độ. Vậy mô hình cho đúng chiều của sự thay đổi nhưng không đúng độ lớn của nó. Một phép thử với ít ẩn số hơn đến từ cùng nghiên cứu đó. Năm người chạy đã chạy ở tốc độ cao nhất trên một máy chạy bộ nghiêng xuống $\qty{6}{°}$ và nghiêng lên $\qty{9}{°}$ [@weyand2000]. Khi chạy xuống dốc, họ đạt $\qty{9.96}{m/s}$ với lực trung bình $2{,}30\,W$; khi chạy lên dốc, $\qty{7.10}{m/s}$ với $1{,}76\,W$. Thời gian vung của họ khác nhau 8 phần trăm [@weyand2000]. Với cùng một người chạy, $L_\mathrm{c}$ và $t_\mathrm{sw}$ gần như như nhau trên hai độ dốc, nên theo @eq:jmp-top-speed tỉ số của hai tốc độ là
$$ \frac{2 \times 2.30 - 1}{2 \times 1.76 - 1} = \frac{3.60}{2.52} = 1.43 , $$
so với tỉ số đo được $9{,}96/7{,}10 = 1{,}40$. Trên một mặt dốc, lực trung bình lên băng chạy cân bằng với thành phần của trọng lượng vuông góc với băng chạy, $W\cos\theta$, không phải $W$. Với các góc này, $\cos\theta$ lớn hơn 0,98, nên phần hiệu chỉnh là nhỏ. @fig:jmp-top-speed cho thấy tốc độ cao nhất mà @eq:jmp-top-speed cho với mỗi lực trung bình, cho hai độ dài tiếp xúc.

::: figure fig:jmp-top-speed {fig=b1-02-top-speed width=0.9}
Tốc độ cao nhất theo lực trung bình trong pha tiếp xúc trên trọng lượng, từ @eq:jmp-top-speed với $t_\mathrm{sw} = \qty{0.34}{s}$, cho $L_\mathrm{c} = \qty{1.0}{m}$ và $\qty{1.2}{m}$; các đường là một mô hình. Hai chấm đen là số đo: những người chạy ở tốc độ cao nhất khi xuống dốc và lên dốc trên một máy chạy bộ nghiêng [@weyand2000]. Chấm ghi Bolt là giá trị mô hình của @ex:jmp-bolt-force. Các đường nét đứt đánh dấu $\qty{6.2}{m/s}$ và $\qty{11.1}{m/s}$, khoảng tốc độ cao nhất của 33 người chạy trong cùng nghiên cứu.
:::

::: example ex:jmp-bolt-force (Lực dưới bàn chân của Bolt)
Usain Bolt đã chạy đoạn từ 60 tới $\qty{70}{m}$ trong cuộc chạy kỉ lục thế giới của mình hết $\qty{0.81}{s}$, với $\qty{12.35}{m/s}$ (M1, @ex:bolt-intervals). Dùng @mod:jmp-runner với $t_\mathrm{sw} = \qty{0.34}{s}$. Tìm lực trung bình và lực đỉnh trên trọng lượng trong pha tiếp xúc của anh, độ dài bước và tần số bước của anh, trước hết với $L_\mathrm{c} = \qty{1.0}{m}$ và sau đó với $L_\mathrm{c} = \qty{1.2}{m}$ cho đôi chân dài của anh.

Với $L_\mathrm{c} = \qty{1.0}{m}$, thời gian tiếp xúc là $t_\mathrm{c} = \qty{1.0}{m}/\qty{12.35}{m/s} = \qty{0.0810}{s}$, và thời gian trên không là
$$ t_\mathrm{a} = \frac{\qty{0.34}{s} - \qty{0.0810}{s}}{2} = \qty{0.1295}{s} . $$
Theo @eq:jmp-step-force, $\bar F_\mathrm{c}/W = 1 + 0{,}1295/0{,}0810 = 2{,}60$, và một nửa hình sin có đỉnh bằng $1{,}571 \times 2{,}60 = 4{,}08$ lần trọng lượng. Theo @eq:jmp-step-length, độ dài bước là $2{,}60 \times \qty{1.0}{m} = \qty{2.60}{m}$, và tần số bước là $1/(\qty{0.2105}{s}) = \qty{4.75}{1/s}$.

<!-- phb:allow N004 the second case of the example, with L_c = 1,2 m, gives t_c and t_a new values -->
Với $L_\mathrm{c} = \qty{1.2}{m}$, $t_\mathrm{c} = \qty{0.0972}{s}$ và $t_\mathrm{a} = \qty{0.1214}{s}$, nên $\bar F_\mathrm{c}/W = 2{,}25$ và đỉnh là $3{,}53\,W$. Độ dài bước là $\qty{2.70}{m}$ và tần số là $\qty{4.57}{1/s}$. Để kiểm tra, $\qty{2.70}{m} \times \qty{4.57}{1/s} = \qty{12.3}{m/s}$.

Chân dài hơn cần lực trung bình $2{,}25\,W$ thay cho $2{,}60\,W$ cho cùng một tốc độ. Một độ dài tiếp xúc lớn cho một thời gian tiếp xúc dài ở cùng tốc độ, và cùng với nó là một lực nhỏ hơn.
:::

Điều gì ngăn một người chạy đi nhanh hơn? Theo @eq:jmp-top-speed, một lực lớn hơn sẽ cho một tốc độ lớn hơn. Weyand và các cộng sự đã hỏi liệu chân có đạt tới lực lớn nhất mà nó có thể tạo ra hay không. Các vận động viên của họ cũng nhảy lò cò về phía trước trên một chân ở tốc độ cao nhất. Khi nhảy lò cò, lực trung bình là $2{,}71\,W$ và đỉnh là $4{,}20\,W$, cả hai đều lớn hơn khi chạy [@weyand2010]. Vậy chân có thể đạp mạnh hơn mức nó đạp khi chạy nước rút. Sự khác biệt nằm ở thời gian: các lần tiếp xúc khi nhảy lò cò kéo dài $\qty{0.160}{s}$, so với $\qty{0.108}{s}$ khi chạy. Họ kết luận rằng giới hạn của tốc độ là thời gian ngắn nhất mà một chân có thể tạo ra một lực lớn, không phải lực lớn nhất [@weyand2010]. Trong @mod:jmp-runner, một cuộc chạy nhanh hơn cần một lực lớn hơn trong một pha tiếp xúc ngắn hơn, và các cơ không thể tăng lực đủ nhanh.

Mô hình cũng cho thấy vì sao phỏng đoán về đôi chân nhanh hơn là không đúng. Một thời gian vung ngắn hơn cũng sẽ làm tăng tốc độ, theo @eq:jmp-top-speed. Nhưng thời gian vung của người chạy chậm và người chạy nhanh là như nhau [@weyand2000]. Phần lớn mọi người có thể vung một chân về phía trước gần nhanh bằng một vận động viên chạy nước rút. Đạp $2{,}5$ lần trọng lượng cơ thể xuống mặt đất trong chưa tới một phần mười giây thì không.

::: check chk:jmp-running
1. Một người chạy bộ có $t_\mathrm{c} = \qty{0.25}{s}$ và $t_\mathrm{a} = \qty{0.10}{s}$. Lực thẳng đứng trung bình trong pha tiếp xúc bằng bao nhiêu lần trọng lượng? Tần số bước là bao nhiêu?
2. Trong @mod:jmp-runner với $L_\mathrm{c} = \qty{1.0}{m}$ và $t_\mathrm{sw} = \qty{0.34}{s}$, một người chạy cần lực trung bình trên trọng lượng bằng bao nhiêu để có tốc độ cao nhất $\qty{8}{m/s}$? Để có $\qty{10}{m/s}$?
3. Ở một tốc độ cao nhất đều, vì sao thành phần về phía trước của lực mặt đất cộng lại gần bằng không trong một bước, trong khi thành phần thẳng đứng cộng lại bằng trọng lượng nhân với thời gian của bước?
4. Một người chạy trên Mặt Trăng, nơi trọng lượng bằng một phần sáu trọng lượng trên Trái Đất, giữ nguyên thời gian tiếp xúc và thời gian vung. Theo @eq:jmp-step-force, lực trung bình trong pha tiếp xúc thay đổi thế nào?
:::
