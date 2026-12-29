# Tổng Hợp Công Thức — ME2009 Kỹ Thuật Điều Khiển Tự Động (L1–L14)

> Nguồn kiểm chứng: Slide bài giảng ME2009 (Dương Văn Tú, ĐHBK TP.HCM — HCMUT), đối chiếu từ 3 ledger L01–L05, L06–L10, L11–L14.  
> Quy ước trích dẫn: `[L X / S Y]` = Lecture X, Slide Y. Mọi công thức, bảng tra và cảnh báo lỗi in slide bám sát 100% nội dung bài giảng.

---

## 1. Sơ đồ khối & Đồ thị dòng tín hiệu (SFG)

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Tín hiệu sai lệch (Error) | $e(t) = r(t) - y(t)$ | $r(t)$: giá trị đặt; $y(t)$: ngõ ra; $e(t)$: sai lệch (cùng đơn vị biến điều khiển) | `[L2 / S9]`; vòng kín hồi tiếp âm |
| Khối đơn (Single block) | $Y(s) = U(s)\cdot G(s)$ | $U(s)$: ngõ vào; $G(s)$: hàm truyền; $Y(s)$: ngõ ra | `[L2 / S28]`; điều kiện đầu bằng $0$ |
| Mắc nối tiếp (Series) | $G_{eq}(s) = G_1(s)G_2(s)G_3(s)$ | $G_i(s)$: hàm truyền từng khối (2 khối: $G_1 G_2$) | `[L2 / S28, S54; L8 / S5]` |
| Mắc song song (Parallel) | $G_{eq}(s) = G_1(s) + G_2(s) + G_3(s)$ | $G_i(s)$: hàm truyền từng nhánh (2 khối: $G_1 + G_2$) | `[L2 / S29; L8 / S5]` |
| Hồi tiếp âm (Negative feedback) | $\dfrac{Y(s)}{R(s)} = \dfrac{G(s)}{1 + G(s)H(s)}$ | $G(s)$: nhánh tiến; $H(s)$: nhánh hồi tiếp | `[L2 / S30, S42; L8 / S6]` |
| Hồi tiếp âm đơn vị ($H=1$) | $\dfrac{Y(s)}{R(s)} = \dfrac{C(s)G(s)}{1 + C(s)G(s)}$ | $C(s)$: bộ điều khiển; $G(s)$: đối tượng | `[L8 / S7]` |
| Hồi tiếp dương (Positive feedback) | $\dfrac{Y(s)}{R(s)} = \dfrac{G(s)}{1 - G(s)H(s)}$ | $G(s)$: nhánh tiến; $H(s)$: nhánh hồi tiếp | `[L2 / S39]` |

### Bảng quy tắc biến đổi tương đương sơ đồ khối & SFG `[L2 / S32–S36, S45]`

| Thao tác | Quy tắc biến đổi | Ghi chú |
| --- | --- | --- |
| Dời $G(s)$ qua điểm cộng về phía trước (xuôi chiều) | Thêm $1/G(s)$ vào nhánh còn lại đi vào điểm cộng | `[L2 / S32]` |
| Dời $G(s)$ qua điểm cộng về phía sau (ngược chiều) | Thêm $G(s)$ vào nhánh còn lại đi vào điểm cộng | `[L2 / S33]` |
| Dời $G(s)$ qua điểm rẽ nhánh về phía trước (xuôi chiều) | Nhân bản $G(s)$ lên nhánh rẽ | `[L2 / S34]` |
| Dời $G(s)$ qua điểm rẽ nhánh về phía sau (ngược chiều) | Thêm $1/G(s)$ vào nhánh còn lại không chứa $G(s)$ ban đầu | `[L2 / S35, S39–S40]` (S35: nhánh thẳng; S39–40: nhánh rẽ) |
| Chuyển hồi tiếp không đơn vị về đơn vị | Đặt $1/H(s)$ trước điểm cộng và đưa $H(s)$ vào nhánh tiến | `[L2 / S36]` |
| Quy ước SFG (Signal Flow Graph) | Nút = tín hiệu; Nhánh = khối; phép tổng ngầm tại nút luôn là **cộng (+)** | `[L2 / S45]`; slide không trình bày công thức Mason |

---

## 2. Biến đổi Laplace & Hàm truyền

### 2.1 Định nghĩa, bảng cặp cơ bản & tính chất `[L7]`

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Biến đổi Laplace một phía | $F(s) = \int_0^\infty f(t)e^{-st}\,dt$ | $s = \sigma + j\omega$; $t$ (s); $\omega$ (rad/s) | `[L7 / S6–S7]`; $f(t)=0$ với $t<0$. **Lỗi slide L7 S6:** ghi `sec⁻¹ ≡ Hz` cho $s$, thực tế $\omega$ tính bằng rad/s |
| Xung đơn vị (Unit impulse) | $\delta(t) \leftrightarrow 1$ | $\int_0^\infty f(t)\delta(t)\,dt = f(0)$ | `[L7 / S13–S14]`; đáp ứng xung $g(t)=\mathcal{L}^{-1}\{G(s)\}$ |
| Nấc đơn vị (Unit step) | $u(t) \leftrightarrow \dfrac{1}{s}$ | — | `[L7 / S14]` |
| Hàm dốc (Ramp) | $t \leftrightarrow \dfrac{1}{s^2}$ | $t$ (s) | `[L7 / S14]` |
| Hàm mũ tắt dần | $e^{-at} \leftrightarrow \dfrac{1}{s+a}$ | $a$: hằng số thực/phức | `[L7 / S14]` |
| Hàm $t\cdot e^{-at}$ | $t e^{-at} \leftrightarrow \dfrac{1}{(s+a)^2}$ | — | `[L7 / S14]` |
| Hàm sin / cos | $\sin(\omega t) \leftrightarrow \dfrac{\omega}{s^2+\omega^2}$ ; $\cos(\omega t) \leftrightarrow \dfrac{s}{s^2+\omega^2}$ | $\omega$ (rad/s) | `[L7 / S14]` |
| Tính tuyến tính | $\mathcal{L}\{af(t)+bg(t)\} = aF(s)+bG(s)$ | $a, b$: hằng số | `[L7 / S17]` |
| Dịch thời gian (Time delay) | $\mathcal{L}\{f(t-a)u(t-a)\} = e^{-as}F(s)$ | $a > 0$ (s) | `[L7 / S18]` |
| Dịch tần số (Frequency shift) | $\mathcal{L}\{e^{-at}f(t)\} = F(s+a)$ | $a$: hằng số | `[L7 / S19]` |
| Định lý giá trị đầu (IVT) | $\lim_{t\to 0^+} f(t) = \lim_{s\to\infty} sF(s)$ | — | `[L7 / S20]` |
| Định lý giá trị cuối (FVT) | $\lim_{t\to\infty} f(t) = \lim_{s\to 0} sF(s)$ | — | `[L7 / S21]`; chỉ hợp lệ khi mọi cực của $sF(s)$ nằm trong nửa mặt phẳng trái mở (LHP) |
| Tích chập (Convolution) | $\mathcal{L}\{f(t)*g(t)\} = F(s)G(s)$ | $*$: toán tử tích chập | `[L7 / S22]`. **Lỗi slide S23:** in dấu chấm thay vì $*$ |
| Đạo hàm bậc 1 & bậc 2 | $\mathcal{L}\{f'\} = sF(s) - f(0)$ ; $\mathcal{L}\{f''\} = s^2F(s) - sf(0) - f'(0)$ | $f(0), f'(0)$: điều kiện đầu | `[L7 / S25–S26]` |
| Đạo hàm bậc $n$ (tổng quát) | $\mathcal{L}\{f^{(n)}\} = s^n F(s) - s^{n-1}f(0) - \dots - f^{(n-1)}(0)$ | $f^{(k)}(0)$: các điều kiện đầu | `[L7 / S27]` |
| Đạo hàm bậc $n$ (điều kiện đầu $0$) | $\mathcal{L}\left\{\dfrac{d^n y}{dt^n}\right\} = s^n Y(s)$ | $n \in \mathbb{N}$ | `[L7 / S28]`; mọi điều kiện đầu bằng $0$ |

### 2.2 Hàm truyền, Cực & Không `[L8]`

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Hàm truyền tổng quát | $G(s) = \dfrac{Y(s)}{U(s)} = \dfrac{b_m s^m + \dots + b_0}{a_n s^n + \dots + a_0}$ | $m$: bậc tử; $n$: bậc mẫu | `[L8 / S4, S12]`; điều kiện đầu $=0$. Proper ($m\le n$, khả thi); Strictly proper ($m<n$); Improper ($m>n$, không khả thi) `[L8 / S14]` |
| Phương trình đặc trưng, Cực & Không | $D(s) = 0$ (Cực `×`); $N(s) = 0$ (Không `○`) | $G(s) = N(s)/D(s)$ | `[L8 / S19–S22, S32]`; cực quyết định ổn định & tốc độ; điểm không (zero) làm đổi dáng quá độ, không làm đổi tính ổn định |
| Hàm truyền PID lý tưởng | $C(s) = K_p + \dfrac{K_i}{s} + K_d s$ | $K_p, K_i, K_d$: hệ số PID | `[L8 / S13]`; điều kiện đầu $=0$ |
| Hệ chuẩn bậc 1 | $G(s) = \dfrac{K}{\tau s + 1}$ | $K$: hệ số khuếch đại tĩnh; $\tau$: hằng số thời gian (s) | `[L8 / S16]` |
| Hệ chuẩn bậc 2 | $G(s) = \dfrac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ | $\omega_n$: tần số tự nhiên (rad/s); $\zeta$: hệ số giảm chấn | `[L8 / S17]` |
| Hằng số thời gian từ cực trội | $\tau = \dfrac{1}{\lvert \operatorname{Re}(p) \rvert}$ ; triệt tiêu cực–không: $\dfrac{s-z}{s-p}\approx 1$ | $p$: cực trội (dominant pole) | `[L8 / S32–S35]`. **Lỗi slide L8 S31:** $\lvert\operatorname{Re}\rvert$ lớn $\to$ tắt dần nhanh (không phải dao động nhanh); $\lvert\operatorname{Im}\rvert$ lớn $\to$ dao động nhanh |

---

## 3. Đáp ứng thời gian (Hệ bậc 1 & bậc 2)

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Phân rã đáp ứng | $y(t) = y_{tr}(t) + y_{ss}(t)$ | $y_{tr}$: quá độ; $y_{ss}$: xác lập | `[L4 / S5]` |
| PT vi phân hệ bậc 1 & cơ học quay | $\tau \dot{y}(t) + y(t) = K u(t)$ ; $J\dot{\omega} + b\omega = T_m$ ; $\dot{y} = \dfrac{Ku-y}{\tau}$ | $\tau$ (s); $K$: hệ số khuếch đại DC | `[L4 / S4, S7, S10–S12]` |
| Đáp ứng nấc đơn vị bậc 1 | $y(t) = K\left(1 - e^{-t/\tau}\right)$ | Tại $t=\tau$: $y(\tau)\approx 0.632K$ | `[L4 / S6–S7; L8 / S36]` |
| Thời gian xác lập bậc 1 | $t_s = -\tau\ln(\Delta)$ ; $t_s(5\%)\approx 3\tau$ ; $t_s(2\%)\approx 4\tau$ | $\Delta$: dung sai ($0.05$ hoặc $0.02$) | `[L8 / S38]`; trên slide `[L4 / S6, S35]` ghi $T_s\approx 4\tau$ / $4\text{–}5\tau$ |
| Cập nhật Euler rời rạc (bậc 1) | $y(k+1) = y(k) + \dfrac{\Delta t}{\tau}\big(K u - y(k)\big)$ | $\Delta t$: bước thời gian (s) | `[L4 / S33–S34]` |
| PT vi phân hệ bậc 2 & lò xo–giảm chấn | $\ddot{y} + 2\zeta\omega_n \dot{y} + \omega_n^2 y = K\omega_n^2 u$ ; $m\ddot{x}+c\dot{x}+kx=F(t)$ | $\omega_n=\sqrt{k/m}$ (rad/s); $\zeta=\dfrac{c}{2\sqrt{mk}}$ | `[L4 / S13–S14]`. **Lỗi slide L4 S9:** ký hiệu $dt$ thiếu mũ bình phương |
| Cực & hình học bậc 2 ($0<\zeta<1$) | $p = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$ ; $\sigma = \zeta\omega_n$ ; $\tau = \dfrac{1}{\zeta\omega_n}$ ; $\omega_d = \omega_n\sqrt{1-\zeta^2}$ ; $\lvert p\rvert = \omega_n$ ; $\cos\theta = \zeta$ | $\omega_d$: tần số dao động có giảm chấn (rad/s); $\theta$: góc so với trục thực âm | `[L8 / S37; L9 / S19–S20]` |
| Tín hiệu chuẩn đặt vào | Step: $A$; Ramp: $At$; Triangle: $\dfrac{2A}{T}t$ / $2A-\dfrac{2A}{T}t$; Sinusoid: $A\sin(2\pi ft)$ | $A$: biên độ; $T$: chu kỳ (s); $f$: tần số (Hz) | `[L4 / S18–S23]`; kèm xung Impulse (diện tích giữ nguyên) và Multi-step |
| Đáp ứng nấc đơn vị bậc 2 ($0<\zeta<1$, $K=1$) | $y(t) = 1 - \dfrac{1}{\sqrt{1-\zeta^2}}e^{-\zeta\omega_n t}\sin(\omega_d t + \varphi)$ | $\varphi$: góc pha ban đầu (rad) | `[L8 / S37]` |
| Thời gian tăng $10\text{–}90\%$ | $t_r \approx \dfrac{0.8 + 2.5\zeta}{\omega_n}$ | $t_r$ (s); $\omega_n$ (rad/s) | `[L4 / S25]` (quy ước xấp xỉ trên slide) |
| Thời gian tăng $0\text{–}100\%$ | $t_r \approx \dfrac{1.8}{\omega_n}$ | $t_r$ (s); $\omega_n$ (rad/s) | `[L4 / S25; L10 / S9]` (quy ước xấp xỉ trên slide; lưu ý khi $\zeta > 0.4$ hai công thức có thể đảo thứ tự lớn/nhỏ do giáo trình gốc dùng $1.8/\omega_n$ cho $10\text{–}90\%$) |
| Thời gian đạt đỉnh ($t_p$) | $t_p = \dfrac{\pi}{\omega_n\sqrt{1-\zeta^2}}$ | $t_p$ (s) | `[L4 / S26]`; áp dụng $0<\zeta<1$ |
| Độ vọt lố phần trăm ($POT$) | $POT = \dfrac{y_{peak}-y_{ss}}{\lvert y_{ss}\rvert}\times 100\% = e^{-\frac{\zeta\pi}{\sqrt{1-\zeta^2}}}\times 100\%$ | $POT$ (%) | `[L4 / S27; L10 / S8]`; $0<\zeta<1$. **Lỗi slide L4 S27:** thiếu $\times 100\%$ trong công thức |
| Thời gian xác lập ($\pm 2\%$) | $t_s(2\%) \approx \dfrac{4}{\zeta\omega_n}$ | $t_s$ (s) | `[L4 / S28; L10 / S10]` |
| Thời gian xác lập ($\pm 5\%$) | $t_s(5\%) \approx \dfrac{3}{\zeta\omega_n}$ | $t_s$ (s) | `[L4 / S29; L10 / S10]` |
| Sai số xác lập ($e_{ss}$) | $e_{ss} = \lim_{t\to\infty} e(t) = r_{ss} - y_{ss}$ | cùng đơn vị với $r, y$ | `[L4 / S30]` |

### Bảng phân loại chế độ giảm chấn bậc 2 `[L4 / S15; L9 / S21]`

| Giá trị $\zeta$ | Chế độ giảm chấn | Đặc điểm đáp ứng |
| --- | --- | --- |
| $\zeta = 0$ | Không giảm chấn (Undamped) | Dao động điều hòa duy trì không tắt |
| $0 < \zeta < 1$ | Thiếu giảm chấn (Underdamped) | Dao động tắt dần, có vọt lố ($POT > 0$) |
| $\zeta = 1$ | Giảm chấn tới hạn (Critically damped) | Nhanh nhất trong nhóm không dao động, không vọt lố |
| $\zeta > 1$ | Quá giảm chấn (Overdamped) | Không dao động, đáp ứng chậm |

---

## 4. Điều khiển PID & Chỉnh định Ziegler–Nichols

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| PID song song (liên tục) | $u(t) = K_p e(t) + K_i \int e(\tau)\,d\tau + K_d \dfrac{de(t)}{dt}$ | $K_p, K_i, K_d$: hệ số tỷ lệ, tích phân, vi phân | `[L5 / S9, S12, S14, S16]` |
| Ngõ ra xác lập bộ P (mẫu bậc 1) | $y_{ss} = \dfrac{K_p}{1 + K_p}$ | Với hệ $\dot{y} = u - y$, đặt $r = 1$ | `[L5 / S20]`. **Lỗi slide L5 S20:** in `Kp (1 + Kp)` thiếu dấu gạch phân số |
| Vi phân trên tín hiệu đo (chống derivative kick) | $u_d(t) = -K_d \dfrac{dy(t)}{dt}$ | Rời rạc: `-Kd*(y(k)-y_prev)/dt` | `[L5 / S41, S50]` |
| PID số dạng gia số / vận tốc (Incremental / Velocity PID) | $u(k) = u(k-1) + K_p\big(e(k)-e(k-1)\big) + K_i T e(k) + \dfrac{K_d}{T}\big(e(k)-2e(k-1)+e(k-2)\big)$ | $T$: chu kỳ lấy mẫu (s); xuất phát từ $\dot{u}=K_p\dot{e}+K_ie+K_d\ddot{e}$ | `[L5 / S42–S45]`; không lưu tổng tích phân, dễ anti-windup, bumpless transfer, rate limiting |

### Bảng ảnh hưởng tăng thông số PID `[L5 / S19]`

| Thông số tăng | $t_r$ (Rise time) | $POT$ (Overshoot) | $t_s$ (Settling time) | $e_{ss}$ (Steady-state error) |
| --- | --- | --- | --- | --- |
| $K_p \uparrow$ | Giảm ($\downarrow$) | Tăng ($\uparrow$) | Thay đổi ít | Giảm ($\downarrow$) |
| $K_i \uparrow$ | Giảm ($\downarrow$) | Tăng ($\uparrow$) | Tăng ($\uparrow$) | Triệt tiêu ($=0$) |
| $K_d \uparrow$ | Thay đổi ít | Giảm ($\downarrow$) | Giảm ($\downarrow$) | Không ảnh hưởng |

### Bảng chỉnh định Ziegler–Nichols (1942) `[L5 / S31, S33, S35, S37]`

> Lưu ý: Công thức kinh nghiệm (thường cho $POT \approx 20\text{–}40\%$); vòng hở dùng $(R, L)$ và vòng kín dùng $(K_u, P_u)$ (KHÔNG dùng $T_u$).

| Bộ điều khiển | Vòng hở — độ dốc $R$, trễ $L$ `[L5 / S33]` | Vòng kín — hệ số tới hạn $K_u$, chu kỳ $P_u$ `[L5 / S35]` |
| --- | --- | --- |
| **P** | $K_p = \dfrac{1}{RL}$ | $K_p = 0.5K_u$ |
| **PI** | $K_p = \dfrac{0.9}{RL}$ ; $T_i = \dfrac{L}{0.3}$ | $K_p = 0.45K_u$ ; $T_i = \dfrac{P_u}{1.2}$ |
| **PID** | $K_p = \dfrac{1.2}{RL}$ ; $T_i = 2L$ ; $T_d = 0.5L$ | $K_p = 0.6K_u$ ; $T_i = \dfrac{P_u}{2}$ ; $T_d = \dfrac{P_u}{8}$ |

---

## 5. Tính ổn định & Tiêu chuẩn Routh–Hurwitz

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Ổn định BIBO | $\lvert r(t)\rvert \le M \Rightarrow \lvert y(t)\rvert \le N$ | $M, N > 0$ hữu hạn | `[L9 / S5]` |
| Điều kiện cần Routh–Hurwitz | Mọi hệ số $a_0,\dots,a_n$ hiện diện và cùng dấu | $D(s)=a_n s^n+\dots+a_0=0$ | `[L9 / S27]`; thiếu hệ số hoặc trái dấu $\Rightarrow$ không ổn định |
| Hàng đầu bảng Routh | Hàng $s^n$: $a_n, a_{n-2}, \dots$ ; Hàng $s^{n-1}$: $a_{n-1}, a_{n-3}, \dots$ | — | `[L9 / S28–S31]` |
| Phần tử hàng kế tiếp | $b_1 = \dfrac{a_{n-1}a_{n-2}-a_n a_{n-3}}{a_{n-1}}$ ; $c_1 = \dfrac{b_1 a_{n-3}-a_{n-1}b_2}{b_1}$ | — | `[L9 / S28–S31]`; số lần đổi dấu cột 1 = số cực bên phải (RHP) `[L9 / S33]` |
| Trường hợp đặc biệt 1 (cột 1 $= 0$, hàng khác $0$) | Thay $0 \to \varepsilon > 0$, xét giới hạn $\varepsilon \to 0^+$ | $\varepsilon$: số dương vô cùng bé | `[L9 / S34–S35]` |
| Trường hợp đặc biệt 2 (cả hàng $= 0$) | Lập đa thức phụ $A(s)$ từ hàng ngay trên; thay hàng $0$ bằng $\dfrac{dA(s)}{ds}$ | Nghiệm $A(s)=0$: cặp đối xứng (trục $j\omega$ hoặc thực đối dấu) | `[L9 / S36–S37]` |

### Bảng phân loại ổn định theo vị trí cực `[L9 / S6, S11, S13–S15]`

| Trạng thái | Vị trí cực | Đáp ứng tự do |
| --- | --- | --- |
| **Ổn định (Stable)** | Mọi cực ở nửa trái mở ($\operatorname{Re}(p) < 0$) | Tắt dần về $0$ |
| **Ổn định biên (Marginally stable)** | Có cực **đơn** trên trục $j\omega$, không có cực RHP | Dao động bị chặn duy trì |
| **Không ổn định (Unstable)** | Có ít nhất 1 cực RHP ($\operatorname{Re}(p) > 0$) HOẶC cực **bội** trên trục $j\omega$ | Tăng không giới hạn |

> **Ghi chú lỗi slide L9:** Tại `[L9 / S42]` (xét $1+G(s)=0$ với $G(s)=\frac{1}{s(s-2)(s+4)}$), slide in nhầm `-9` thay vì `-8.5`; sang `[L9 / S43–S44]` khi thêm bộ điều khiển $C(s)=as+b$, điều kiện ổn định đúng là $b>0$ và $a-b/2>8$.

---

## 6. Thiết kế Gán cực (Pole Placement)

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Ràng buộc góc cực (từ $POT_{max}$) | $\lvert\theta\rvert \le \arccos(\zeta_{min})$ ; $\zeta_{min} = \dfrac{-\ln(POT/100)}{\sqrt{\pi^2 + \ln^2(POT/100)}}$ | $POT$ (%) | `[L10 / S8, S13–S17]` |
| Ràng buộc tần số tự nhiên (từ $t_{r,max}$) | $\omega_n \ge \dfrac{1.8}{t_{r,max}}$ | $\omega_n$ (rad/s); $t_r$ (s) | `[L10 / S9, S13–S17]` |
| Ràng buộc phần thực (từ $t_{s,max}$, tiêu chuẩn $2\%$) | $\operatorname{Re}(s) \le -\dfrac{4}{t_{s,max}}$ | Với $5\%$: $t_s = 3/(\zeta\omega_n)$ | `[L10 / S10, S13–S17]`. **Ghi chú L10 S15:** đảo quy ước dấu $\sigma<0$ so với $\sigma>0$ ở các slide khác |
| PT đặc trưng (CE) với bộ **PD** | $D(s) + (K_d s + K_p)N(s) = 0$ | $G_c = K_p + K_d s$; zero $z = -K_p/K_d$ | `[L10 / S20]`; hồi tiếp âm đơn vị, $G_p = N(s)/D(s)$ |
| PT đặc trưng (CE) với bộ **PI** | $sD(s) + (K_p s + K_i)N(s) = 0$ | $G_c = K_p + K_i/s$; zero $z = -K_i/K_p$ + cực tại $0$ | `[L10 / S21]`. **Lỗi slide S21:** mẫu $G_{cl}$ in dư `/s` sau khi đã nhân $s$ vào $D(s)$ |
| PT đặc trưng (CE) với bộ **PID** | $sD(s) + (K_d s^2 + K_p s + K_i)N(s) = 0$ | $G_c = K_p + K_i/s + K_d s$; 2 zero + cực tại $0$ | `[L10 / S22]`. **Lỗi slide S22:** mẫu $G_{cl}$ in dư `/s` tương tự S21 |
| Sai số xác lập tổng quát & Loại 0 (nấc, với PD) | $e_{ss} = \dfrac{1}{1 + G_{ol}(0)}$ ; với PD: $e_{ss} = \dfrac{1}{1 + K_p G_p(0)} \neq 0$ | $G_{ol}(0)$: độ lợi DC vòng hở | `[L10 / S23–S25]`; Loại 0 cần PI/PID để $e_{ss}=0$; Loại 1 đạt $e_{ss}=0$ ngay với P/PD |
| So khớp hệ số đa thức | $D_{cl}(s) \equiv D^*(s) = (s-s_1)\cdots(s-s_k)$ | $s_i$: các cực mong muốn | `[L10 / S26–S27]` |
| Quy tắc đặt cực không trội | $\lvert\operatorname{Re}(\text{cực không trội})\rvert \ge (4\text{–}5)\times \lvert\operatorname{Re}(\text{cực trội})\rvert$ | — | `[L10 / S32–S34]`. **Lỗi slide S34:** ghi `p = 8, 20` thiếu dấu trừ ($p=-8, -20$) |

---

## 7. Đáp ứng tần số & Giản đồ Bode

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Đáp ứng xác lập hình sin & dạng phức | $y_{ss}(t) = X\lvert G(j\omega)\rvert \sin\!\big(\omega t + \angle G(j\omega)\big)$ ; $\lvert G\rvert = \sqrt{\operatorname{Re}^2+\operatorname{Im}^2}$ ; $\angle G = \tan^{-1}(\operatorname{Im}/\operatorname{Re})$ | $X$: biên độ vào; $\omega$ (rad/s) | `[L11 / S9–S12]`. **Lỗi slide S9:** in $\lvert G(s)\rvert_{s=j\omega}$ |
| Dạng Bode chuẩn | $G(s) = K \dfrac{s^m \prod (1 + s/\omega_{z_i})}{s^n \prod (1 + s/\omega_{p_j})}$ | $\omega_{z_i}, \omega_{p_j}$: tần số gãy (rad/s) | `[L11 / S16, S19]`. **Lỗi slide S19:** thiếu dấu trị tuyệt đối |
| Đường tiệm cận biên độ ban đầu | Qua $(\omega=1,\; 20\log_{10}\lvert K\rvert)$ và $(\omega=10,\; 20\log_{10}\lvert K\rvert + 20(m-n))$ | Biên độ (dB) | `[L11 / S25]` |
| Nội suy pha tuyến tính | $\varphi(\omega_{\text{end}}) = \varphi(\omega_{\text{start}}) + \text{slope}\cdot\log_{10}\!\left(\dfrac{\omega_{\text{end}}}{\omega_{\text{start}}}\right)$ | slope ($^\circ$/dec) | `[L11 / S36]` |
| Đỉnh & tần số cộng hưởng bậc 2 | $M_r = \dfrac{1}{2\zeta\sqrt{1-\zeta^2}}$ ; $\omega_r = \omega_n\sqrt{1-2\zeta^2}$ | $\omega_r$ (rad/s) | `[L11 / S43]`; áp dụng khi $\zeta < 1/\sqrt{2}$ |
| Tần số băng thông ($\omega_{BW}$) | $\lvert G(j\omega_{BW})\rvert = 0.707\,\lvert G(0)\rvert$ (mức $-3\text{ dB}$) | $\omega_{BW}$ (rad/s) | `[L11 / S44]` |
| Tần số cắt biên / cắt pha | $\lvert G(j\omega_{gc})\rvert = 1$ ($0\text{ dB}$) ; $\angle G(j\omega_{pc}) = -180^\circ$ | $\omega_{gc}, \omega_{pc}$ (rad/s) | `[L11 / S45–S46]` |
| Độ dự trữ biên (GM) & pha (PM) | $\text{GM}_{\text{dB}} = -20\log_{10}\lvert G(j\omega_{pc})\rvert$ ; $\text{PM} = 180^\circ + \angle G(j\omega_{gc})$ | GM (dB); PM ($^\circ$) | `[L11 / S48–S50]`; ổn định khi $\text{GM}>0\text{ dB}$, $\text{PM}>0^\circ$. Mục tiêu thực tế: **$\text{GM}\ge 6\text{ dB}$, $\text{PM}\ge 30^\circ\text{–}45^\circ$**. **Lỗi slide S49:** nhãn `GM` đặt gần $\omega_{gc}$ |

### Bảng biên độ & pha tiệm cận Bode `[L11 / S20–S26, S32–S36]`

| Nhân tử | Biên độ (dB) / Độ dốc | Pha ($^\circ$) / Dải dốc pha |
| --- | --- | --- |
| Hằng số $K > 0$ | Phẳng tại $20\log_{10} K$ dB | $0^\circ$ |
| Hằng số $K < 0$ | Phẳng tại $20\log_{10}\lvert K\rvert$ dB | $\pm 180^\circ$ |
| $(j\omega)^N$ (gốc, tử) | $+20N$ dB/dec | $+90^\circ N$ |
| $1/(j\omega)^N$ (gốc, mẫu) | $-20N$ dB/dec | $-90^\circ N$ |
| $(1 + j\omega/\omega_z)$ | $0$ ($\omega<\omega_z$); $+20$ dB/dec ($\omega>\omega_z$) | $0^\circ \to +45^\circ(\omega_z) \to +90^\circ$; $+45^\circ$/dec trên $[\omega_z/10, 10\omega_z]$ |
| $1/(1 + j\omega/\omega_p)$ | $0$ ($\omega<\omega_p$); $-20$ dB/dec ($\omega>\omega_p$) | $0^\circ \to -45^\circ(\omega_p) \to -90^\circ$; $-45^\circ$/dec trên $[\omega_p/10, 10\omega_p]$ |
| Cặp zero phức | $+40$ dB/dec ($\omega>\omega_n$) | $0^\circ \to +90^\circ(\omega_n) \to +180^\circ$ |
| Cặp cực phức $\dfrac{1}{1+2\zeta(j\omega/\omega_n)+(j\omega/\omega_n)^2}$ | $-40$ dB/dec ($\omega>\omega_n$) | $0^\circ \to -90^\circ(\omega_n) \to -180^\circ$ |

---

## 8. Cảm biến, Xử lý tín hiệu, Lọc RC, Lấy mẫu & ADC

### 8.1 Tín hiệu chuẩn, cảm biến & đo lường `[L12]`

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Vòng dòng $4\text{–}20\text{ mA}$ | $I = 4 + 16\dfrac{x}{x_{FS}}$ | $I$ (mA); $R=250\,\Omega \to 1\text{–}5\text{ V}$ | `[L12 / S13]`; $0\text{ mA}$ = phát hiện đứt dây |
| Quy tắc băng thông cảm biến / lọc / lấy mẫu | $\text{BW}_{sensor} \ge (5\text{–}10)f_{loop}$ ; $5f_{loop} \le f_c \le f_s/2$ ; $f_s \approx (10\text{–}20)f_{bw}$ | Tần số (Hz) | `[L12 / S70, S104, S118]` |
| Encoder tương đối ($\times 4$) | $N = 4\cdot\text{PPR}$ ; $\Delta\theta = \dfrac{360^\circ}{4\cdot\text{PPR}}$ ; $\omega = \dfrac{2\pi\Delta N}{4\cdot\text{PPR}\cdot T}$ | $\Delta N$: số xung; $T$: chu kỳ đo (s); $\omega$ (rad/s) | `[L12 / S19]` |
| Encoder tuyệt đối (mã Gray) | $\Delta\theta = \dfrac{360^\circ}{2^N}$ ; $g = b \oplus (b \gg 1)$ | $N$: số bit; $b$: nhị phân; $g$: mã Gray | `[L12 / S21]` |
| Biến trở / LVDT / Tacho | $V_{out} = V_s\dfrac{x}{L}$ ; $V_{out} = Kx$ ; $V = K_t\omega$ | $x$ (m); $V$ (V); $\omega$ (rad/s) | `[L12 / S15–S16, S23]` |
| Nhiệt điện trở NTC (mô hình $\beta$) | $R(T) = R_0\exp\!\left[\beta\left(\dfrac{1}{T}-\dfrac{1}{T_0}\right)\right]$ ; $V_{out} = V_s\dfrac{R_{NTC}}{R+R_{NTC}}$ | $T, T_0$ (**K**, $T_0=298.15\text{ K}$); $R$ ($\Omega$) | `[L12 / S25–S26]`; bắt buộc dùng Kelvin |
| RTD Pt100 | $R(T) = R_0(1+\alpha T)$ | $R_0=100\,\Omega$ tại $0^\circ\text{C}$; $\alpha=0.00385/^\circ\text{C}$ | `[L12 / S27–S33]`; 2 dây: $R_t+2R_L$; 4 dây Kelvin: $R_t=V/I$ |
| Cặp nhiệt điện & LM35 | $E \approx S(T_h - T_c)$ ; LM35: $10\text{ mV}/^\circ\text{C}$ | $E$ (V hoặc mV); $T$ ($^\circ$C) | `[L12 / S35–S36]` |
| Strain gauge & Load cell | $\dfrac{\Delta R}{R} = GF\cdot\varepsilon$ ($GF\approx 2$) ; $V_{out} = S_c V_s\dfrac{F}{F_{rated}}$ | $\varepsilon$: biến dạng; $F$ (N) | `[L12 / S38–S39]` |
| Siêu âm HC-SR04 | $c = 331.3 + 0.606T$ ; $d = \dfrac{ct}{2}$ ; $d\,[\text{cm}] = \dfrac{t\,[\mu\text{s}]}{58.0}$ | $c$ (m/s); $T$ ($^\circ$C); $d$ (m hoặc cm) | `[L12 / S43–S44]` |
| Bộ lọc bù IMU (Complementary) | $\theta = 0.98(\theta + \omega\Delta t) + 0.02\theta_{acc}$ | $\theta$ (rad hoặc $^\circ$); $\omega$ (rad/s hoặc $^\circ$/s) | `[L12 / S45–S49]` |
| Đo dòng (Shunt & ACS712) | $V_{sh}=IR_{sh}$ ; $P=I^2R_{sh}$ ; $V_{out}=2.5+SI$ | ACS712: $S=185/100/66\text{ mV/A}$ ($5/20/30\text{ A}$) | `[L12 / S50, S52]` |
| Chỉ tiêu sai số tĩnh | $\text{span}=y_{max}-y_{min}$ ; $S=\dfrac{\Delta y}{\Delta x}$ ; $\text{Linearity}=\dfrac{\max\lvert y-y_{ideal}\rvert}{\text{span}}\times 100\%\text{ FS}$ ; $\text{Hysteresis}=\dfrac{\Delta_{max}}{\text{FS}}\times 100\%$ | Offset: $y=x+b$; Gain: $y=(1+g)x$ | `[L12 / S57–S64]` |
| Động học cảm biến bậc 1 | $G(s)=\dfrac{K}{\tau s+1}$ ; $t_r\approx 2.2\tau$ ; $t_s\approx 4\tau$ ; $f_b=\dfrac{1}{2\pi\tau}\approx \dfrac{0.35}{t_r}$ | $t_r$ ($10\text{–}90\%$); $t_s$ ($2\%$); $f_b$ (Hz) | `[L12 / S65–S68]` |
| Hiệu chuẩn 1 điểm & 2 điểm | 1 điểm: $y_{corr}=y-(y_{ref,read}-y_{ref})$ ; 2 điểm: $G = \dfrac{x_2-x_1}{y_2-y_1}$, $x = x_1 + G(y-y_1)$ | $(y_1,x_1),(y_2,x_2)$: 2 điểm chuẩn | `[L12 / S72–S73]`; hiệu chuẩn 1 điểm chỉ bù offset |
| Lan truyền sai số RSS | $e_{tot} = \sqrt{e_1^2 + e_2^2 + e_3^2}$ | Sai số thành phần độc lập | `[L12 / S76]`; trường hợp xấu nhất = tổng tuyến tính |

### 8.2 Op-amp, Cầu Wheatstone, Lọc RC, Lấy mẫu & ADC `[L12]`

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Đệm (Buffer) | $V_{out} = V_{in}$ | V | `[L12 / S79–S86]` |
| Khuếch đại đảo (Inverting) | $V_{out} = -\dfrac{R_f}{R_i}V_{in}$ | $R_f, R_i$ ($\Omega$) | `[L12 / S79–S86]` |
| Khuếch đại không đảo | $V_{out} = \left(1+\dfrac{R_f}{R_i}\right)V_{in}$ | $R_f, R_i$ ($\Omega$) | `[L12 / S79–S86]` |
| Mạch cộng đảo (Summing) | $V_{out} = -R_f\left(\dfrac{V_1}{R_1}+\dfrac{V_2}{R_2}\right)$ | V, $\Omega$ | `[L12 / S79–S86]` |
| Mạch trừ (Difference) | $V_{out} = \dfrac{R_f}{R_i}(V_2 - V_1)$ | V, $\Omega$ | `[L12 / S79–S86]` |
| Dịch mức & nhân tỷ lệ | $V_{ADC} = G V_s + V_{off}$ | V | `[L12 / S79–S86]` |
| Cầu phân áp & Hiệu ứng tải | $V_{out} = V_s\dfrac{R_2}{R_1+R_2}$ ; có tải $R_L$: thay $R_2 \to R_2 \parallel R_L$ | $R_1, R_2, R_L$ ($\Omega$) | `[L12 / S87–S88]`; dùng mạch đệm (buffer) để tránh sụt áp do tải |
| Tích độ lợi–băng thông (GBW) | $f_{-3\text{dB}} = \dfrac{\text{GBW}}{G}$ | Hz | `[L12 / S95]` |
| Cầu Wheatstone (điều kiện cân bằng) | $R_1 R_4 = R_2 R_3$ | Sơ đồ: $R_1$ trên-trái, $R_2$ dưới-trái, $R_3$ trên-phải, $R_4$ dưới-phải | `[L12 / S89]`. **Cảnh báo lỗi slide L12 S89:** text in sai `$R_1R_3=R_2R_4$` |
| Cầu Wheatstone (tuyến tính hóa) | Quarter: $\dfrac{V_s\Delta R}{4R}$ ; Half: $\dfrac{V_s\Delta R}{2R}$ ; Full: $\dfrac{V_s\Delta R}{R}$ | $\Delta R \ll R$; $V_s$ (V) | `[L12 / S89–S91]` |
| Khuếch đại đo lường INA (3 op-amp) | $G = 1 + \dfrac{2R}{R_g}$ | $R, R_g$ ($\Omega$) | `[L12 / S93]` |
| Lọc thông thấp RC (LPF) | $\tau = RC$ ; $G(s)=\dfrac{1}{RCs+1}$ ; $f_c=\dfrac{1}{2\pi RC}$ ; $\lvert G(f)\rvert=\dfrac{1}{\sqrt{1+(f/f_c)^2}}$ | Tại $f_c$: $0.707$ ($-3\text{ dB}$), $-45^\circ$, $-20\text{ dB/dec}$ (bậc $n$: $-20n\text{ dB/dec}$, $-45^\circ n$) | `[L12 / S100–S105]`; tổng hằng số trễ $\tau_{tot}\approx \tau_s+\tau_f$ |
| Lọc thông thấp số (Digital LPF) | $y[k] = y[k-1] + \alpha\big(x[k]-y[k-1]\big)$ ; $\alpha = \dfrac{T}{\tau + T}$ | $T$: chu kỳ lấy mẫu (s) | `[L12 / S106]` |
| Trung bình trượt $N$ mẫu | $y[k]=\dfrac{1}{N}\sum_{i=0}^{N-1}x[k-i]$ ; nhiễu giảm $\propto \dfrac{1}{\sqrt{N}}$ ; trễ $= \dfrac{N-1}{2}$ mẫu | $N$: số mẫu cửa sổ | `[L12 / S107]` |
| Nyquist–Shannon & Aliasing | $f_s > 2f_{max}$ ; $f_N = \dfrac{f_s}{2}$ ; $f_a = \lvert f - n f_s\rvert$ | $n = \operatorname{round}(f/f_s)$; Hz | `[L12 / S113, S115–S116]` |
| ADC — bước lượng tử (LSB) & chọn số bit | $\text{LSB} = q = \dfrac{V_{ref}}{2^N}$ ; chọn $N$: $\dfrac{\text{range}}{\text{res}} \le 2^N$ | $N$: số bit; $V_{ref}$ (V) | `[L12 / S120–S125]`; quy ước **nghiêm ngặt $2^N$** |
| ADC — sai số lượng tử & SNR | $\lvert e_q\rvert \le \dfrac{q}{2}$ ; $e_{rms} = \dfrac{q}{\sqrt{12}}$ ; $\text{SNR} = 6.02N + 1.76\text{ dB}$ | $V = \text{code}\cdot\dfrac{V_{ref}}{2^N}$ | `[L12 / S120–S124, S127–S130]`; SAR (10–16 bit, nhanh) vs Sigma-Delta (16–24 bit, chậm) |

---

## 9. Cơ cấu chấp hành, Động cơ, Công suất PWM/MOSFET & DAC

### 9.1 Cơ cấu chấp hành & động cơ `[L4, L13]`

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Công suất & hiệu suất | $\eta = \dfrac{P_{out}}{P_{in}}$ ; $P_{out} = T\omega$ (quay) hoặc $Fv$ (tịnh tiến) | $P$ (W); $T$ (N·m); $\omega$ (rad/s); $F$ (N); $v$ (m/s) | `[L13 / S9, S11]` |
| Động cơ DC (PT điện – cơ) | $V = IR + L\dfrac{dI}{dt} + k_e\omega$ ; $T = k_t I$ ; $J\dfrac{d\omega}{dt} = T - B\omega - T_L$ | SI: $k_e = k_t = k$; $J$ ($\text{kg}\cdot\text{m}^2$); $B$ (N·m·s/rad) | `[L4 / S4; L13 / S16–S17]` |
| Đặc tính cơ động cơ DC | $\omega_0 = \dfrac{V}{k_e}$ ; $T_{stall} = \dfrac{k_t V}{R}$ ; $\omega = \omega_0\!\left(1 - \dfrac{T}{T_{stall}}\right)$ | $\omega_0$: tốc độ không tải; $T_{stall}$: mô-men kẹt | `[L13 / S16–S17]` |
| Động cơ DC xấp xỉ bậc 1 | $\tau_m = \dfrac{JR}{k^2}$ ; $K = \dfrac{1}{k}$ ; $G(s) = \dfrac{K}{\tau_m s+1}$ ; $f_{bw}=\dfrac{1}{2\pi\tau_m}$ ; $t_{98\%}=4\tau_m$ | $\tau_m$ (s); $f_{bw}$ (Hz) | `[L13 / S49–S52]` |
| Hộp giảm tốc (Gearbox) | $\omega_{out} = \dfrac{\omega}{n}$ ; $T_{out} = n\eta_g T$ ; $b_{out} = \dfrac{b_{motor}}{n}$ | $n$: tỉ số truyền; $\eta_g$: hiệu suất; $b$: độ rơ | `[L13 / S19, S48]` |
| Động cơ BLDC (tần số điện) | $f_e = \dfrac{pn}{60}$ | $p$: số cặp cực; $n$ (rpm); $f_e$ (Hz) | `[L13 / S21]` |
| Động cơ bước (Stepper) | $\theta_s = \dfrac{360^\circ}{\text{steps/rev}}$ ; $\theta = N_p\theta_s$ ; $n\,[\text{rpm}] = \dfrac{60 f_p \theta_s}{360^\circ}$ | $N_p$: số xung; $f_p$: tần số xung (Hz) | `[L13 / S22–S24]` |
| RC Servo ($50\text{ Hz}$ / $20\text{ ms}$) | $\theta = 180^\circ\dfrac{t - 1\text{ ms}}{1\text{ ms}}$ | $1.0\text{ ms}\to 0^\circ$; $1.5\text{ ms}\to 90^\circ$; $2.0\text{ ms}\to 180^\circ$ | `[L13 / S27]` |
| Tổn hao Relay / SSR | Relay: $P = I^2 R$ ; SSR: $P = V_{on}I$ | $P$ (W) | `[L13 / S30]` |
| Solenoid | $F = \dfrac{B^2 A}{2\mu_0}$ | $\mu_0 = 4\pi\times 10^{-7}\text{ H/m}$; $B$ (T); $A$ ($\text{m}^2$) | `[L13 / S32]` |
| Khí nén & Thủy lực | $F = pA = p\dfrac{\pi D^2}{4}$ ; $v = \dfrac{Q}{A}$ ; $p = \dfrac{F_1}{A_1} = \dfrac{F_2}{A_2}$ ; $P = pQ$ | $p$ (Pa); $Q$ ($\text{m}^3$/s); khí nén $6\text{–}10$ bar, thủy lực $100\text{–}300$ bar | `[L13 / S33–S37]` |
| Gia nhiệt & Peltier | $P = \dfrac{V^2}{R}$ ; $Q = mc\Delta T$ ; $t = \dfrac{Q}{P}$ ; $\text{COP} = \dfrac{Q_c}{P_{el}}$ ; $Q_h = Q_c + P_{el}$ | $Q$ (J); $P$ (W) | `[L13 / S38–S40]` |
| Độ phân giải lệnh PWM | $\Delta = \dfrac{\text{range}}{N_{levels}-1}$ | Khác quy ước $2^N$ của ADC/DAC | `[L13 / S44–S47]` |
| Vùng chết & băng thông cơ cấu | $\omega = k(V - V_{dz})$ ; $\text{BW}_{act} \ge (3\text{–}5)f_{loop}$ | $V_{dz}$: điện áp vùng chết | `[L13 / S44–S47, S53]` |

### 9.2 Mạch công suất PWM/MOSFET & DAC `[L13]`

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| Tổn hao tuyến tính vs đóng cắt | Tuyến tính: $P_T = (V_s - V_m)I$ ; Đóng cắt: $P_T = D I^2 R_{on}$ | $D$: duty cycle | `[L13 / S57–S68]` |
| PWM & độ gợn dòng | $T = \dfrac{1}{f}$ ; $D = \dfrac{t_{on}}{T}$ ; $V_{avg} = D V_s$ ; $\Delta I = \dfrac{(1-D)D V_s}{fL}$ | $f > 20\text{ kHz}$: ngoài ngưỡng nghe; $\Delta I$ cực đại tại $D=0.5$ | `[L13 / S57–S68]` |
| BJT kích cực B | $I_B \ge \dfrac{I_C}{\beta_f}$ ; $R_B = \dfrac{V_{pin}-V_{BE}}{I_B}$ | $\beta_f$: hệ số khuếch đại dòng | `[L13 / S57–S68]` |
| Tổn hao dẫn MOSFET | Liên tục: $P = I^2 R_{DS(on)}$ ; PWM: $P_M = D I^2 R_{DS(on)}$ | $R_{DS(on)}$ ($\Omega$) | `[L13 / S57–S68]` |
| Diode hồi tiếp (Flyback) | $v = L\dfrac{di}{dt}$ ; $v_{max} = V_s + V_D$ ; $P_D = V_F I(1-D)$ | $V_F, V_D$: sụt áp diode | `[L13 / S57–S68]` |
| So sánh IC cầu H | L298 (BJT, sụt $2\text{–}4\text{ V}$): $P = V_{drop}I$ ; DRV8871 (MOSFET): $P = I^2 R_{on}$ | — | `[L13 / S57–S68]` |
| DAC & bước lượng tử (LSB) | $V_{out} = V_{ref}\dfrac{D}{2^N}$ ; $\text{LSB} = \dfrac{V_{ref}}{2^N}$ | $D$: mã số vào; $N$: số bit | `[L13 / S70–S80]`; quy ước **nghiêm ngặt $2^N$** |
| DAC R-2R 3-bit | $V_{out} = V_{ref}\left(\dfrac{b_2}{2} + \dfrac{b_1}{4} + \dfrac{b_0}{8}\right)$ | $b_2, b_1, b_0 \in \{0,1\}$ | `[L13 / S70–S80]` |
| DAC PWM + lọc RC | $f_c = \dfrac{1}{2\pi RC}$ ; $V_{out} = D V_s$ ; $t_s \approx 4RC$ ; $\Delta V \approx \dfrac{D(1-D)V_s}{fRC}$ | $\Delta V$: điện áp gợn | `[L13 / S70–S80]` |
| Bộ giữ bậc 0 (ZOH) & ngõ ra dòng $4\text{–}20\text{ mA}$ | $G_{ZOH}(s) \approx e^{-sT/2}$ ; $I = 4 + 16\dfrac{u}{100}\text{ mA}$ | Độ trễ ZOH $T/2$ (s); $u$ ($0\text{–}100\%$) | `[L13 / S77, S80]` |

### Bảng trạng thái cầu H (H-Bridge) `[L13 / S57–S68]`

| Trạng thái khóa | Tác động động cơ | Ghi chú |
| --- | --- | --- |
| `Q1 + Q4` ON | Quay thuận (Forward) | Bình thường |
| `Q2 + Q3` ON | Quay nghịch (Reverse) | Bình thường |
| `Q2 + Q4` ON | Hãm (Brake) | Ngắn mạch hai đầu động cơ |
| Tất cả OFF | Thả trôi (Coast) | Cắt dòng |
| `Q1 + Q2` hoặc `Q3 + Q4` ON | **CẤM** (Shoot-through) | Chập nguồn trực tiếp |

---

## 10. Điều khiển nhị phân, Hysteresis, Schmitt Trigger & Điều khiển tuần tự

| Đại lượng / Khái niệm | Công thức | Ký hiệu & Đơn vị SI | Điều kiện áp dụng / Ghi chú |
| --- | --- | --- | --- |
| On-Off, ngưỡng áp & tuổi thọ do chattering | $u \in \{0,1\}$ ; $V_{th}=k_s r$ ; $t_{life} = \dfrac{N_{max}}{f_{switch}}$ | $N_{max}$: số lần đóng/ngắt tối đa; $f_{switch}$: tần suất đóng/ngắt (lần/s, tính trực tiếp theo $N_{max}$); $k_s$: độ nhạy cảm biến | `[L14 / S4–S9, S12, S14]` |
| Dải trễ Hysteresis | $y_L = r - \delta$ ; $y_H = r + \delta$ ; $W = 2\delta$ | Gia nhiệt: $y<y_L\Rightarrow u=1$, $y>y_H\Rightarrow u=0$; làm lạnh đảo ngược | `[L14 / S15–S19, S22]`; có tính nhớ |
| Chu kỳ tuyến tính, bồn nước & tuổi thọ Relay | $t_{on}=\dfrac{W}{a}$ ; $t_{off}=\dfrac{W}{b}$ ; $T=W\!\left(\dfrac{1}{a}+\dfrac{1}{b}\right)$ ; $v_{up}=\dfrac{Q_{in}-Q_{out}}{A}$ (hoặc $\dfrac{Q_{in}}{A}$ nếu không xả khi bơm), $v_{down}=\dfrac{Q_{out}}{A}$ ; $N=\dfrac{N_{op}}{2}$ ; $T_{min}=\dfrac{t_{year}}{N}$ ; $W=\dfrac{T_{min}}{1/a+1/b}$ | $a, b$: tốc độ tăng/giảm; $t_{year}\approx 3.15\times 10^7\text{ s}$ | `[L14 / S17–S18, S23]`; **1 chu kỳ = 2 lần đóng/ngắt** |
| Lò nhiệt bậc 1 (PT động học) | $\tau\dfrac{dT}{dt} = -(T - T_a) + Ku$ ; $K = R_{th}P$ ; $\tau = R_{th}C$ ; $T_\infty = T_a + K$ | $T_a$: nhiệt độ môi trường | `[L14 / S36–S43]` |
| Gia nhiệt / Làm nguội (hàm mũ) & thời gian chuyển mức | Nóng: $T(t)=T_\infty-(T_\infty-T_0)e^{-t/\tau}$, $t=\tau\ln\dfrac{T_\infty-T_0}{T_\infty-T_1}$ ; Nguội: $T(t)=T_a+(T_0-T_a)e^{-t/\tau}$, $t=\tau\ln\dfrac{T_0-T_a}{T_1-T_a}$ | $T_0$: nhiệt độ đầu; $T_1$: nhiệt độ đích | `[L14 / S36–S38]` |
| Chu kỳ giới hạn lò nhiệt (hàm mũ) | $t_{on}=\tau\ln\!\dfrac{T_\infty-y_L}{T_\infty-y_H}$ ; $t_{off}=\tau\ln\!\dfrac{y_H-T_a}{y_L-T_a}$ ; $T = t_{on}+t_{off}$ | Biên độ dao động $\pm W/2$ | `[L14 / S40]` |
| Ảnh hưởng thời gian trễ $t_d$ | $\Delta T = \dfrac{T_\infty - y_H}{\tau}t_d$ ; biên độ đỉnh–đỉnh $= W + 2\Delta T$ | $t_d$ (s) | `[L14 / S42]`; xấp xỉ tuyến tính đối xứng khi $t_d \ll \tau$ theo slide |
| Duty cycle xác lập lò nhiệt | $D = \dfrac{r - T_a}{K}$ | $r$: nhiệt độ đặt | `[L14 / S43]` |
| **Schmitt Trigger đảo** — đối xứng ($\pm V_{sat}$) | $k=\dfrac{R_1}{R_1+R_2}$ ; $V_H=+V_{sat}k$ ; $V_L=-V_{sat}k$ ; $\Delta V=2V_{sat}k$ ; $R_2=\dfrac{R_1}{k}-R_1$ | $V_{in}$ đưa vào ngõ `−`, $R_1$ nối đất | `[L14 / S28–S33]`; **CHỈ có Schmitt đảo trong slide** |
| **Schmitt Trigger đảo** — có $V_{ref}$ ($\pm V_{sat}$) | $V_H = \dfrac{V_{ref}R_2 + V_{sat}R_1}{R_1+R_2}$ ; $V_L = \dfrac{V_{ref}R_2 - V_{sat}R_1}{R_1+R_2}$ | $V_{ref}$ (V) | `[L14 / S28–S33]` |
| **Schmitt Trigger đảo** — đơn cực ($0$ đến $V_{out}$) | $k=\dfrac{R_1}{R_1+R_2}=\dfrac{V_H-V_L}{V_{out}}$ ; $R_2=\dfrac{R_1}{k}-R_1$ ; $V_{ref}=V_L\dfrac{R_1+R_2}{R_2}$ | **KHÔNG có hệ số $2$** | `[L14 / S28–S33]` |
| Ngưỡng IR, mạch NPN lái relay & PNP Robot dò line | $V_{th}=\dfrac{V_{white}+V_{black}}{2}$ ; $R_{LED}=\dfrac{V_{cc}-V_F}{I_F}$ ; NPN: $R_B=\dfrac{V_{out}-V_{BE}}{I_C/\beta}$ ; PNP: $R_B=\dfrac{V_{cc}-V_{EB}-V_{OP}}{I_C/\beta}$ | $V_{th}$ (V); $R_B, R_{LED}$ ($\Omega$) | `[L14 / S50, S53–S60]` |
| Logic bước tuần tự (SFC đơn giản hóa) | `Step 1 = Step 0 AND Transition 1` ; `Step i = Step i-1 AND Transition i` ; `Action i = Step i` | Logic nhị phân bước/chuyển tiếp | `[L6 / S32]`; **không** latching; slide không trình bày phương trình tự giữ GRAFCET chuẩn |

### Bảng chân trị Robot dò line (2 cảm biến IR + Schmitt đảo + PNP) `[L14 / S53–S60]`

> Quy ước: $S=1$ vạch đen (động cơ OFF); $S=0$ nền trắng (động cơ ON).

| Trạng thái cảm biến $(S_L, S_R)$ | Động cơ trái / phải | Hành vi robot |
| --- | --- | --- |
| `(0, 0)` | `M_L = 1, M_R = 1` | Đi thẳng |
| `(1, 0)` | `M_L = 0, M_R = 1` | Rẽ trái |
| `(0, 1)` | `M_L = 1, M_R = 0` | Rẽ phải |
| `(1, 1)` | `M_L = 0, M_R = 0` | Dừng |

### Ký hiệu & lưu ý chính Điều khiển tuần tự (SFC / Khóa liên động) `[L6 / S22–S24, S29–S30, S34–S36]`

| Thành phần | Quy ước / Lưu ý |
| --- | --- |
| Lưu đồ (Flowchart) | Terminator (hình oval), Process (hình chữ nhật), Decision (hình thoi) |
| SFC / Grafcet | Bước thường `S1` (chữ nhật đơn), Bước đầu `S0` (**khung đôi**), Chuyển tiếp (gạch ngang) |
| Rẽ nhánh / hội tụ | **OR**: gạch ngang **đơn** (chọn 1 nhánh); **AND**: gạch ngang **đôi** (chạy song song) |
| Khóa liên động (Interlocking) | Phần cứng: tiếp điểm NC phụ chặn cuộn dây đối nghịch (`K2` NC nối tiếp cuộn `K1` và ngược lại). Phần mềm: **lưu ý lỗi slide S35** thiếu `ELSE ... = 0` và gõ sai `Reverse _cmd` |
| Dừng khẩn cấp (E-stop) | Chỉ là tín hiệu điều khiển, **không** thay thế cầu dao cắt nguồn vật lý |

---

## Phụ lục tra cứu nhanh lệnh MATLAB `[L1, L4, L5, L7, L8, L9, L10, L11]`

| Nhóm | Lệnh / Cú pháp | Chức năng / Lưu ý |
| --- | --- | --- |
| Môi trường & đồ thị `[L1 / S32–S34]` | `clc`, `clear`, `clear all`, `close all`, `who`, `whos`, `help`, `disp`, `size`, `length`, `zeros`, `ones`, `linspace`, `plot`, `grid on`, `xlabel`, `ylabel`, `title`, `legend`, `hold on` | Quản lý workspace, tạo mảng, vẽ đồ thị |
| Mô phỏng Euler bậc 1 `[L4 / S33–S34]` | `y(k+1) = y(k) + dt*(K*u - y(k))/tau;` | Cập nhật rời rạc hệ bậc 1 |
| PID đạo hàm trên đo `[L5 / S49–S50]` | `u = Kp*e + Ki*integ - Kd*(y(k)-y_prev)/dt;` | Tránh derivative kick |
| Biến đổi Laplace `[L7 / S33–S37]` | `syms t s`, `laplace(f,t,s)`, `ilaplace(Y,s,t)`, `simplify(y)`, `tf(num,den)`, `step(G)`, `feedback(Kp*G,1)` | Symbolic Laplace (`syms` bắt buộc trước) & mô phỏng vòng kín |
| Hàm truyền & đáp ứng `[L8 / S40–S43, S49]` | `tf`, `step`, `pole`, `zero`, `pzmap`, `impulse`, `stepinfo`, `series`, `feedback` | Phân tích cực/không, đáp ứng nấc/xung |
| Ổn định `[L9 / S46–S47]` | `roots(den)`, `all(real(roots(den))<0)`, `pzmap(sys)`, `isstable(sys)` | Kiểm tra cực LHP |
| Gán cực PD/PID `[L10 / S41–S45]` | `tf([Kd Kp],[1])`, `tf([Kd Kp Ki],[1 0])`, `feedback(Gc*Gp,1)`, `pzmap`, `pole`, `step`, `stepinfo(y,t)` | Tạo bộ PD/PID và kiểm chứng vòng kín |
| Giản đồ Bode & biên dự trữ `[L11 / S52–S59, S63]` | `conv(p1,p2)`, `bodeplot(sys)`, `bode(sys)`, `[Gm, Pm, Wcg, Wcp] = margin(sys)`, `bandwidth(feedback(sys,1))` | **Lưu ý:** `Gm` là tuyến tính ($\to$ `20*log10(Gm)` để ra dB); `Wcg` $= \omega_{pc}$, `Wcp` $= \omega_{gc}$ |
